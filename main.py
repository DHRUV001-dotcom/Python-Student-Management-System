print("================================")
print(" STUDENT MANAGEMENT SYSTEM")
print("================================")

students = []

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")
        course = input("Enter course: ")

        student = {
            "name": name,
            "roll": roll,
            "course": course
        }
.
        students.append(student)
        print("Student added successfully!")

    elif choice == "2":
        for student in students:
            print(student)

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")