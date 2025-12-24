from app.db import get_db_connection

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS halls (
        hall_name TEXT PRIMARY KEY,
        capacity INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        hall_name TEXT,
        people_count INTEGER
    )
    """)

    halls = [
        ("A", 50),
        ("B", 100),
        ("C", 200),
        ("D", 350),
        ("E", 500),
        ("F", 1000)
    ]

    cursor.executemany(
        "INSERT OR IGNORE INTO halls VALUES (?, ?)", halls
    )

    conn.commit()
    conn.close()
