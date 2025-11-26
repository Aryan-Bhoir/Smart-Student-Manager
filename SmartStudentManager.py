import mysql.connector
import datetime

# ---------------------- DATABASE CONNECTION ----------------------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",       
    database="studentdb"
)
cursor = db.cursor()

# ---------------------- VALIDATION FUNCTION ----------------------
def get_input(prompt):
    value = input(prompt).strip()
    while value == "":
        print("Input cannot be empty! Try again.")
        value = input(prompt).strip()
    return value

# ---------------------- LOGIN SYSTEM ----------------------
def login():
    print("=========== Admin Login ===========")

    while True:
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username == "aryan" and password == "demo1234":
            print("Login Successful!\n")
            return True
        else:
            print("Invalid Credentials! Try Again...\n")


# ---------------------- FUNCTIONS ----------------------

def add_student():
    print("\n--- Add New Student ---")
    name = get_input("Enter Name: ")
    age = get_input("Enter Age: ")
    course = get_input("Enter Course: ")

    query = "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)"
    values = (name, age, course)

    cursor.execute(query, values)
    db.commit()

    log_action(f"Added student: {name}")
    print("Student Added Successfully!\n")


def view_students():
    print("\n--- Student List ---")
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    if not rows:
        print("No students found.\n")
        return

    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Course: {row[3]}")
    print()


def search_student_by_id():
    print("\n--- Search Student by ID ---")
    sid = get_input("Enter Student ID: ")

    cursor.execute("SELECT * FROM students WHERE id = %s", (sid,))
    row = cursor.fetchone()

    if row:
        print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Course: {row[3]}\n")
    else:
        print("Student Not Found!\n")


def search_student_by_name():
    print("\n--- Search Student by Name ---")
    name = get_input("Enter Student Name: ")

    cursor.execute("SELECT * FROM students WHERE name LIKE %s", (f"%{name}%",))
    rows = cursor.fetchall()

    if rows:
        for row in rows:
            print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Course: {row[3]}")
    else:
        print("No matching students found!\n")
    print()


def update_student():
    print("\n--- Update Student ---")
    sid = get_input("Enter Student ID to Update: ")

    cursor.execute("SELECT * FROM students WHERE id = %s", (sid,))
    row = cursor.fetchone()

    if not row:
        print("Student Not Found!\n")
        return

    print("Enter New Details:")
    name = get_input("New Name: ")
    age = get_input("New Age: ")
    course = get_input("New Course: ")

    query = "UPDATE students SET name=%s, age=%s, course=%s WHERE id=%s"
    values = (name, age, course, sid)

    cursor.execute(query, values)
    db.commit()

    log_action(f"Updated student ID: {sid}")
    print("Student Updated Successfully!\n")


def delete_student():
    print("\n--- Delete Student ---")
    sid = get_input("Enter Student ID to Delete: ")

    cursor.execute("DELETE FROM students WHERE id = %s", (sid,))
    db.commit()

    if cursor.rowcount > 0:
        log_action(f"Deleted student ID: {sid}")
        print("Student Deleted Successfully!\n")
    else:
        print("Student Not Found!\n")

# ---------------------- MENU ----------------------

def menu():
    while True:
        print("===================================")
        print("     Student Management System      ")
        print("===================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student by ID")
        print("4. Search Student by Name")
        print("5. Update Student")
        print("6. Delete Student")
        print("7. Exit")
        print("===================================")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student_by_id()
        elif choice == '4':
            search_student_by_name()
        elif choice == '5':
            update_student()
        elif choice == '6':
            delete_student()
        elif choice == '7':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")

# ---------------------- START PROGRAM ----------------------
if login():
    menu()
