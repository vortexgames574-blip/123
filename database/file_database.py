from database.database import get_connection


def initialize_files():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS content_files
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            content_id INTEGER NOT NULL,

            file_name TEXT NOT NULL,

            file_path TEXT NOT NULL
        )
        """
    )

    conn.commit()

    conn.close()