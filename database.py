
import sqlite3

def connect_db():
    return sqlite3.connect("students.db")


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

    if records:
        for student in records:
            print(student)
    else:
        print("No students found!")

    conn.close()


def search_student(roll):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE roll = ?", (roll,)
    )
    student = cursor.fetchone()

    print(student if student else "Student not found!")
    conn.close()


def update_student(roll, name, course):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE students SET name = ?, course = ? WHERE roll = ?",
        (name, course, roll)
    )

    conn.commit()

    if cursor.rowcount:
        print("Student updated successfully!")
    else:
        print("Student not found!")

    conn.close()


def delete_student(roll):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE roll = ?", (roll,)
    )

    conn.commit()

    if cursor.rowcount:
        print("Student deleted successfully!")
    else:
        print("Student not found!")

    conn.close()

