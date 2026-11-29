import sqlite3
from pathlib import Path

DATABASE = Path(__file__).parent / "users.db"

def create_database():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)

    # Prediction history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            student_name TEXT NOT NULL,
            study_time INTEGER NOT NULL,
            attendance REAL NOT NULL,
            previous_marks REAL NOT NULL,
            assignment TEXT NOT NULL,
            predicted_marks REAL NOT NULL,
            performance TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
    connection.commit()
    connection.close()

def register_user(username, email, hashed_password):
    connection = sqlite3.connect(DATABASE)
    try:
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO users (username, email, password)
            VALUES (?, ?, ?)
        """, (username, email, hashed_password))
        connection.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        connection.close()


def get_user(email):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    connection.close()

    return user


def save_prediction(
    user_id,
    student_name,
    study_time,
    attendance,
    previous_marks,
    assignment,
    predicted_marks,
    performance
):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO predictions (
            user_id,
            student_name,
            study_time,
            attendance,
            previous_marks,
            assignment,
            predicted_marks,
            performance
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        student_name,
        study_time,
        attendance,
        previous_marks,
        assignment,
        predicted_marks,
        performance
    ))

    connection.commit()
    connection.close()


def get_predictions(user_id):

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT student_name, study_time, attendance,
               previous_marks, predicted_marks,
               performance, created_at
        FROM predictions
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))

    records = cursor.fetchall()
    connection.close()

    return records
