
import sqlite3


class Database:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                quality TEXT DEFAULT '320k',
                language TEXT DEFAULT 'ar'
            )
        """)
        self.conn.commit()

    def _ensure_user(self, user_id):
        """Make sure the user row exists before updating."""
        self.cursor.execute(
            "INSERT OR IGNORE INTO users (user_id, quality, language) VALUES (?, '320k', 'ar')",
            (user_id,)
        )
        self.conn.commit()

    def get_user_settings(self, user_id):
        self.cursor.execute("SELECT quality, language FROM users WHERE user_id = ?", (user_id,))
        result = self.cursor.fetchone()
        if result:
            return {'quality': result[0], 'language': result[1]}
        return {'quality': '320k', 'language': 'ar'}

    def update_user_quality(self, user_id, quality):
        self._ensure_user(user_id)
        self.cursor.execute("UPDATE users SET quality = ? WHERE user_id = ?", (quality, user_id))
        self.conn.commit()

    def update_user_language(self, user_id, language):
        self._ensure_user(user_id)
        self.cursor.execute("UPDATE users SET language = ? WHERE user_id = ?", (language, user_id))
        self.conn.commit()

    def close(self):
        self.conn.close()
