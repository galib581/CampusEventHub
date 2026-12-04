import sqlite3


class DatabaseManager:
    """Singleton Pattern: Ensures only one SQLite connection exists across the app."""
    _instance = None

    def __new__(cls, db_name: str = "campus_events.db"):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.db_name = db_name
            cls._instance.conn = sqlite3.connect(db_name, check_same_thread=False)
            cls._instance._init_tables()
        return cls._instance

    @classmethod
    def get_instance(cls, db_name: str = "campus_events.db"):
        return cls(db_name)

    @classmethod
    def reset_instance(cls):
        if cls._instance is not None:
            cls._instance.conn.close()
            cls._instance = None

    def _init_tables(self):
        cur = self.conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                venue TEXT NOT NULL,
                event_date TEXT NOT NULL,
                capacity INTEGER NOT NULL
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS registrations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                event_id INTEGER NOT NULL,
                ticket_code TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'CONFIRMED'
            )
        """)
        self.conn.commit()