import sqlite3
from pathlib import Path

from data.demo_data import DEMO_CONTENT


DB_PATH = Path(__file__).parent / "content_manager.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        platform TEXT NOT NULL,
        date_time TEXT NOT NULL,
        status TEXT NOT NULL,
        budget REAL NOT NULL,
        priority TEXT DEFAULT 'Средний'
    )
    """)

    # Добавляем колонку priority для старых баз
    cursor.execute("PRAGMA table_info(contents)")
    columns = [column[1] for column in cursor.fetchall()]

    if "priority" not in columns:
        cursor.execute("""
        ALTER TABLE contents
        ADD COLUMN priority TEXT DEFAULT 'Средний'
        """)

    conn.commit()

    seed_demo_data(cursor)

    conn.commit()
    conn.close()


def seed_demo_data(cursor):

    cursor.execute(
        "SELECT COUNT(*) FROM contents"
    )

    count = cursor.fetchone()[0]

    if count > 0:
        return

    for item in DEMO_CONTENT:

        cursor.execute(
            """
            INSERT INTO contents
            (
                title,
                platform,
                date_time,
                status,
                budget,
                priority
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                item.title,
                item.platform,
                item.date_time,
                item.status,
                item.budget,
                "Средний"
            )
        )