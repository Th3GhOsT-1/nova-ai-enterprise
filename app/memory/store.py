import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path("data/nova_memory.sqlite3")

def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''CREATE TABLE IF NOT EXISTS memories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        content TEXT NOT NULL,
        created_at TEXT NOT NULL
    )''')
    return conn

def add_memory(user_id: str, content: str) -> dict:
    with _connect() as conn:
        cur = conn.execute(
            "INSERT INTO memories(user_id, content, created_at) VALUES (?, ?, ?)",
            (user_id, content, datetime.now(timezone.utc).isoformat())
        )
        return {"id": cur.lastrowid, "user_id": user_id, "content": content}

def search_memory(user_id: str, query: str = "", limit: int = 20) -> list[dict]:
    with _connect() as conn:
        rows = conn.execute(
            "SELECT id, content, created_at FROM memories WHERE user_id=? AND content LIKE ? ORDER BY id DESC LIMIT ?",
            (user_id, f"%{query}%", limit)
        ).fetchall()
    return [{"id": r[0], "content": r[1], "created_at": r[2]} for r in rows]
