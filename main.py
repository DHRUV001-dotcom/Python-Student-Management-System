
from database import (
    create_table,
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)


def main():
    create_table()

    while True:
        print("\n================================")
        print("   STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            roll = input("Enter roll number: ")
            course = input("Enter course: ")

            add_student(name, roll, course)

        elif choice == "2":
            print("\n--- Student Records ---")
            view_students()

        elif choice == "3":
            roll = input("Enter roll number: ")
            search_student(roll)

        elif choice == "4":
            roll = input("Enter roll number: ")
            name = input("Enter new name: ")
            course = input("Enter new course: ")

            update_student(roll, name, course)

        elif choice == "5":
            roll = input("Enter roll number: ")
            delete_student(roll)

        elif choice == "6":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
