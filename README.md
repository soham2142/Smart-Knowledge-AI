<<<<<<< HEAD
# Smart Knowledge AI – Intelligent Document Assistant

An AI-powered document assistant built with **Python**, **FastAPI**, and **Google Gemini** that lets users upload PDF documents, chunk and index their content, and ask natural-language questions grounded in the uploaded files.

![Smart Knowledge AI Demo](screenshots/demo.png)

## Features

- **PDF Ingestion & Chunking:** Upload PDF files via FastAPI (`/upload`) with text extraction (`pypdf`) and recursive text chunking (`langchain-text-splitters`).
- **Gemini-Powered Q&A:** Retrieves relevant document chunks and generates contextual answers using the Google Gemini API (`google-genai`).
- **Metadata Tracking:** Logs uploaded filenames, chunk counts, and timestamps in SQLite.
- **Interactive API Docs:** Test endpoints directly via Swagger UI at `/docs`.

## Project Structure

```text
smart-knowledge-ai/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── ingestion.py
│   ├── rag_pipeline.py
│   └── database.py
├── screenshots/
│   └── demo.png
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Tech Stack

- **Language:** Python
- **Backend / API:** FastAPI, Uvicorn
- **LLM / AI:** Google Gemini API (`google-genai`)
- **Document Processing:** `pypdf`, `langchain-text-splitters`
- **Database:** SQLite

## Getting Started

### 1. Clone the repository

```bash
git clone [https://github.com/soham2142/Smart-Knowledge-AI.git](https://github.com/soham2142/Smart-Knowledge-AI.git)
cd Smart-Knowledge-AI
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy `.env.example` to `.env` and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
DATABASE_URL=sqlite:///./smart_knowledge.db
UPLOAD_DIR=./uploaded_pdfs
```

### 4. Run the FastAPI server

```bash
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` in your browser to test `/upload` and `/chat`.
=======
# Smart-Knowledge-AI
>>>>>>> 38188d352f72eed8b836cda0652b3e8a0a2acac7
