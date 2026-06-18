from database.database import get_connection

from models.media_content import MediaContent


class ContentRepository:

    def get_all(self):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute("""
        SELECT
            id,
            title,
            platform,
            date_time,
            status,
            budget,
            priority
        FROM contents
        """)

        rows = cursor.fetchall()

        conn.close()

        return [
            MediaContent(
                row[0],  # id
                row[1],  # title
                row[2],  # platform
                row[3],  # date_time
                row[4],  # status
                row[5],  # budget
                row[6] if row[6] else "Средний"
            )
            for row in rows
        ]

    def add(self, content):

        conn = get_connection()

        cursor = conn.cursor()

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
                content.title,
                content.platform,
                content.date_time,
                content.status,
                content.budget,
                content.priority
            )
        )

        conn.commit()

        conn.close()

    def delete(self, content_id):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM contents
            WHERE id = ?
            """,
            (content_id,)
        )

        conn.commit()

        conn.close()

    def update(self, content):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE contents
            SET
                title = ?,
                platform = ?,
                date_time = ?,
                status = ?,
                budget = ?,
                priority = ?
            WHERE id = ?
            """,
            (
                content.title,
                content.platform,
                content.date_time,
                content.status,
                content.budget,
                content.priority,
                content.content_id
            )
        )

        conn.commit()

        conn.close()

    def next_id(self):
        return None