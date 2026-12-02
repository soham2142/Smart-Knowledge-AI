import sqlite3
from pathlib import Path

DB_PATH = Path("smart_knowledge.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                num_chunks INTEGER NOT NULL,
                uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()


def log_document(filename: str, num_chunks: int):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO documents (filename, num_chunks) VALUES (?, ?)",
            (filename, num_chunks),
        )
        conn.commit()


def list_documents():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, filename, num_chunks, uploaded_at FROM documents ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]