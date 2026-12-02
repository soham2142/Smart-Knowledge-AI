from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel

from app.database import init_db, list_documents, log_document
from app.ingestion import chunk_text, extract_text_from_pdf
from app.rag_pipeline import knowledge_store

app = FastAPI(
    title="Smart Knowledge AI",
    description="Intelligent Document Assistant with PDF ingestion, chunking, and RAG Q&A",
    version="0.1.0",
)


class ChatRequest(BaseModel):
    question: str


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/")
def root():
    return {"status": "running", "project": "Smart Knowledge AI"}


@app.get("/documents")
def get_documents():
    return {"documents": list_documents()}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    content = await file.read()
    text = extract_text_from_pdf(content)
    if not text.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from PDF.")

    chunks = chunk_text(text)
    knowledge_store.add_chunks(file.filename, chunks)
    log_document(file.filename, len(chunks))

    return {
        "message": "PDF processed and indexed successfully",
        "filename": file.filename,
        "chunks_created": len(chunks),
    }


@app.post("/chat")
def chat_with_docs(payload: ChatRequest):
    if not payload.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    return knowledge_store.answer_question(payload.question)