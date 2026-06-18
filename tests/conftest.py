import pytest
import sqlite3
import os

@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    test_db = "content_manager.db"
    # Удаляем старый файл для чистого теста
    if os.path.exists(test_db):
        os.remove(test_db)
    conn = sqlite3.connect(test_db)
    cursor = conn.cursor()
    # Создаём таблицу users
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'USER'
        )
    ''')
    # Создаём таблицу content (если нужна для других тестов)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS content (
            content_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            platform TEXT NOT NULL,
            date_time TEXT NOT NULL,
            status TEXT NOT NULL,
            budget REAL DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()
    yield
    # После тестов можно удалить файл (опционально)
    if os.path.exists(test_db):
        os.remove(test_db)