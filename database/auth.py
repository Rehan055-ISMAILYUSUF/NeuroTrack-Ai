import sqlite3


def signup(username, password):

    conn = sqlite3.connect("database/neurotrack.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO users
            (username, password)
            VALUES (?, ?)
            """,
            (username, password)
        )

        conn.commit()
        return True

    except Exception as e:
        print("ERROR:", e)
        return False

    finally:
        conn.close()


def login(username, password):

    conn = sqlite3.connect("database/neurotrack.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE username = ?
        AND password = ?
        """,
        (username, password)
    )

    user = cursor.fetchone()

    conn.close()

    return user