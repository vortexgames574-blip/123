import sqlite3
from database.user_database import get_db_connection
from models.user import User

class UserRepository:
    def get_by_username(self, username):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, password, role FROM users WHERE username=?", (username,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return User(id=row[0], username=row[1], password=row[2], role=row[3])
        return None

    def create(self, username, hashed_password, role="USER"):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", 
                       (username, hashed_password, role))
        conn.commit()
        conn.close()

    def delete_by_username(self, username):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users WHERE username=?", (username,))
        conn.commit()
        conn.close()

    def change_role(self, username, new_role):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET role = ? WHERE username = ?", (new_role, username))
        conn.commit()
        conn.close()