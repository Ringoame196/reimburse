import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "expenses.db"


def init_db(db_path: Path = DB_PATH) -> None:
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                date TEXT NOT NULL,
                amount INTEGER NOT NULL,
                is_done INTEGER NOT NULL DEFAULT 0 CHECK (is_done IN (0, 1))
            )
            """
        )
        conn.commit()


def get_all_expenses(db_path: Path = DB_PATH) -> list[dict]:
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, content, date, amount FROM expenses WHERE is_done = 0 ORDER BY date DESC, id DESC;"
        ).fetchall()
        return [dict(row) for row in rows]


def get_all_log_expenses(db_path: Path = DB_PATH) -> list[dict]:
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, content, date, amount FROM expenses WHERE is_done = 1 ORDER BY date DESC, id DESC;"
        ).fetchall()
        return [dict(row) for row in rows]


def create_expense(content: str, date: str, amount: int, db_path: Path = DB_PATH) -> dict:
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.execute(
            "INSERT INTO expenses (content, date, amount) VALUES (?, ?, ?)",
            (content, date, amount),
        )
        conn.commit()
        row = conn.execute(
            "SELECT id, content, date, amount FROM expenses WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()
        return dict(row)

def done(expense_id: int, db_path: Path = DB_PATH) -> bool:
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(
            "UPDATE expenses SET is_done = 1 WHERE id = ?",
            (expense_id,),
        )
        conn.commit()
        return cursor.rowcount > 0
