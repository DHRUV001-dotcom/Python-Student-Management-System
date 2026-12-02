
import sqlite3

def connect_db():
    conn = sqlite3.connect("students.db")
    return conn


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll TEXT UNIQUE NOT NULL,
            course TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_student(name, roll, course):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO students (name, roll, course) VALUES (?, ?, ?)",
            (name, roll, course)
        )
        conn.commit()
        print("Student added successfully!")

    except sqlite3.IntegrityError:
        print("Roll number already exists!")

    finally:
        conn.close()


def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    for student in records:
        print(student)

    conn.close()
