import sqlite3


def create_database():

    conn = sqlite3.connect("database/neurotrack.db")
    cursor = conn.cursor()

    # User Logs Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        study REAL,
        scroll REAL,
        sleep REAL,
        exercise REAL,
        mood TEXT,
        focus_score INTEGER
    )
    """)

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_log(
    name,
    age,
    study,
    scroll,
    sleep,
    exercise,
    mood,
    focus_score
):

    conn = sqlite3.connect("database/neurotrack.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO user_logs
    (
        name,
        age,
        study,
        scroll,
        sleep,
        exercise,
        mood,
        focus_score
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """,
    (
        name,
        age,
        study,
        scroll,
        sleep,
        exercise,
        mood,
        focus_score
    ))

    conn.commit()
    conn.close()