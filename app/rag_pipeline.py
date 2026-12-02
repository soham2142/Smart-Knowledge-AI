import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


class GeminiKnowledgeStore:
    def __init__(self):
        self.chunks: list[dict] = []
        api_key = os.getenv("GEMINI_API_KEY", "").strip()
        self.model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()
        self.client = genai.Client(api_key=api_key) if api_key else None

    def add_chunks(self, filename: str, chunks: list[str]):
        for i, chunk in enumerate(chunks):
            self.chunks.append(
                {
                    "filename": filename,
                    "chunk_index": i,
                    "content": chunk,
                }
            )

    def retrieve_relevant_chunks(self, query: str, top_k: int = 4) -> list[dict]:
        query_words = {w.lower() for w in query.split() if len(w) > 2}
        scored = []
        for item in self.chunks:
            content_lower = item["content"].lower()
            score = sum(1 for word in query_words if word in content_lower)
            if score > 0:
                scored.append((score, item))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [item for _, item in scored[:top_k]] or self.chunks[:top_k]

    def answer_question(self, query: str) -> dict:
        if not self.chunks:
            return {
                "answer": "No documents have been indexed yet. Please upload a PDF first.",
                "sources": [],
            }

        matches = self.retrieve_relevant_chunks(query)
        context_text = "\n\n".join(
            f"[{m['filename']} | Chunk {m['chunk_index']}]\n{m['content']}"
            for m in matches
        )

        sources = [
            {"filename": m["filename"], "chunk_index": m["chunk_index"]}
            for m in matches
        ]

        if not self.client:
            return {
                "answer": "GEMINI_API_KEY not set in .env. Showing retrieved context instead.",
                "context_preview": context_text[:600],
                "sources": sources,
            }

        prompt = (
            "Answer the user's question strictly based on the provided document context. "
            "If the answer is not in the context, say you don't have enough information from the document.\n\n"
            f"Context:\n{context_text}\n\n"
            f"Question: {query}"
        )

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )

        return {
            "answer": response.text or "No response generated.",
            "sources": sources,
        }


knowledge_store = GeminiKnowledgeStore()