from database import get_connection

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER,
        salary REAL
    )
    """)

    conn.commit()
    conn.close()

def seed_data():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM records")

    sample_data = [
        (1, "John", 28, 50000),
        (2, "Jane", 35, 65000),
        (3, "Mike", 40, 70000),
        (4, "Anna", 22, 45000)
    ]

    cursor.executemany("INSERT INTO records VALUES (?, ?, ?, ?)", sample_data)

    conn.commit()
    conn.close()