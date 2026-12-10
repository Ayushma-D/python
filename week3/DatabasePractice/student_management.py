import sqlite3

# Connect to database
connection = sqlite3.connect("students.db")

# Create cursor
cursor = connection.cursor()
print("Database connected successfully!")


# Creating the student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT,
    age INTEGER
)
""")

connection.commit()


# Function to add a new student
def add_student():
    name = input("Enter student name: ")
    address = input("Enter student address: ")
    age = int(input("Enter student age: "))

    cursor.execute(
        "INSERT INTO students (name, address, age) VALUES (?, ?, ?)",
        (name, address, age)
    )

    connection.commit()
    print("Student added successfully!")


# Function to search for a student
def search_student():
    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("Student information:")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Address:", student[2])
        print("Age:", student[3])
    else:
        print("Student not found!")


# Function to update student information
def update_student():
    student_id = int(input("Enter student ID to update: "))

    name = input("Enter new name: ")
    address = input("Enter new address: ")
    age = int(input("Enter new age: "))

    cursor.execute("""
    UPDATE students
    SET name = ?, address = ?, age = ?
    WHERE id = ?
    """, (name, address, age, student_id))

    connection.commit()

    if cursor.rowcount > 0:
        print("Student information updated successfully!")
    else:
        print("Student not found!")


# Function to delete a student
def delete_student():
    student_id = int(input("Enter student ID to delete: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# Main menu
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        search_student()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice. Please try again.")


# Closing the database connection
connection.close()

print("Database connection closed.")
