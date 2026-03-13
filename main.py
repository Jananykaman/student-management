import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="student_db"
)

cursor = db.cursor()
def add_student():
    id = int(input("Enter Student ID: "))
    name = input("Enter Name: ")
    marks = int(input("Enter Marks: "))
    dept = input("Enter Department: ")

    query = "INSERT INTO students VALUES (%s,%s,%s,%s)"
    values = (id, name, marks, dept)

    cursor.execute(query, values)
    db.commit()

    print("Student added successfully\n")
def view_students():
    cursor.execute("SELECT * FROM students")

    result = cursor.fetchall()

    print("\nStudent Records")
    print("----------------------")

    for row in result:
        print("ID:", row[0], "Name:", row[1], "Marks:", row[2], "Dept:", row[3])
def search_student():
    sid = int(input("Enter Student ID to search: "))

    query = "SELECT * FROM students WHERE id=%s"
    cursor.execute(query, (sid,))

    result = cursor.fetchone()

    if result:
        print("Student Found:", result)
    else:
        print("Student not found")
def delete_student():
    sid = int(input("Enter Student ID to delete: "))

    query = "DELETE FROM students WHERE id=%s"
    cursor.execute(query, (sid,))
    db.commit()

    print("Student deleted successfully")
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Exiting program")
        break

    else:
        print("Invalid choice")