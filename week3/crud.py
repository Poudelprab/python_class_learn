import sqlite3

# Connect to the database (creates school.db if it doesn't exist)
conn = sqlite3.connect("school.db")
cursor = conn.cursor()

# 2. Create the student table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS student (
        id      INTEGER PRIMARY KEY,
        name    TEXT NOT NULL,
        address TEXT,
        age     INTEGER
    )
""")
conn.commit()


#  CRUD functions
def add_student(id, name, address, age):
    cursor.execute(
        "INSERT INTO student (id, name, address, age) VALUES (?, ?, ?, ?)",
        (id, name, address, age),
    )
    conn.commit()
    print("Student added.")


def search_student(id):
    cursor.execute("SELECT * FROM student WHERE id = ?", (id,))
    row = cursor.fetchone()
    if row:
        print(f"ID: {row[0]} | Name: {row[1]} | Address: {row[2]} | Age: {row[3]}")
    else:
        print("Student not found.")


def update_student(id, name, address, age):
    cursor.execute(
        "UPDATE student SET name = ?, address = ?, age = ? WHERE id = ?",
        (name, address, age, id),
    )
    conn.commit()
    if cursor.rowcount == 0:
        print("Student not found.")
    else:
        print("Student updated.")


def delete_student(id):
    cursor.execute("DELETE FROM student WHERE id = ?", (id,))
    conn.commit()
    if cursor.rowcount == 0:
        print("Student not found.")
    else:
        print("Student deleted.")


def show_all():
    cursor.execute("SELECT * FROM student")
    for row in cursor.fetchall():
        print(row)


# 4. Interactive menu
while True:
    print("\n--- Student Menu ---")
    print("1. Add student")
    print("2. Search student")
    print("3. Update student")
    print("4. Delete student")
    print("5. Show all students")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        id = int(input("ID: "))
        name = input("Name: ")
        address = input("Address: ")
        age = int(input("Age: "))
        add_student(id, name, address, age)
    elif choice == "2":
        search_student(int(input("ID to search: ")))
    elif choice == "3":
        id = int(input("ID to update: "))
        name = input("New name: ")
        address = input("New address: ")
        age = int(input("New age: "))
        update_student(id, name, address, age)
    elif choice == "4":
        delete_student(int(input("ID to delete: ")))
    elif choice == "5":
        show_all()
    elif choice == "6":
        break
    else:
        print("Invalid option, try again.")

# 5. Close the connection
conn.close()
