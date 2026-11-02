students = {
    101: {"Name": "Aman", "Marks": [85, 90, 73]},
    102: {"Name": "Riya", "Marks": [92, 88, 95]},
    103: {"Name": "Karan", "Marks": [74, 80, 82]}
}

def calculate_results(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average

def display_student(roll, student):
    total, average = calculate_results(student["Marks"])

    print("Roll No:", roll, "| Name:", student["Name"],
          "| Marks:", student["Marks"],
          "| Total:", total, "| Average:", round(average, 2))


def add_student():
    roll = int(input("Enter Roll Number: "))

    if roll in students:
        print("[ERROR] Student with Roll Number", roll, "already exists.")
    else:
        name = input("Enter Student Name: ")

        marks = []
        for i in range(3):
            mark = int(input("Enter marks in Subject " + str(i + 1) + ": "))
            marks.append(mark)

        students[roll] = {"Name": name, "Marks": marks}
        print("[SUCCESS] Student", name, "added successfully.")


while True:
    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")

    choice = input("\nEnter choice (1-4): ")

    if choice == "1":
        print("\n--- All Student Records ---")

        for roll, student in students.items():
            display_student(roll, student)

        print("Total Students:", len(students))

    elif choice == "2":
        print("\n--- Add New Student ---")
        add_student()

    elif choice == "3":
        print("\n--- Search Student ---")
        roll = int(input("Enter Roll Number to Search: "))

        if roll in students:
            print("[RECORD FOUND]")
            display_student(roll, students[roll])
        else:
            print("[ERROR] No student found with Roll Number", roll)

    elif choice == "4":
        print("\nThank you for using the Student Records System. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1-4.")