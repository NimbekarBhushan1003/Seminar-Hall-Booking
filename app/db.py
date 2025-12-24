import sqlite3

DB_NAME = "database.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()

    # Create halls table
    conn.execute("""
    CREATE TABLE IF NOT EXISTS halls (
        hall_name TEXT PRIMARY KEY,
        capacity INTEGER
    )
    """)

    # Create bookings table
    conn.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        hall_name TEXT,
        people_count INTEGER,
        booked_at TEXT
    )
    """)

    conn.commit()
    conn.close()
