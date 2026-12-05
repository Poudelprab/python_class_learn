import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS users
                  (id INTEGER PRIMARY KEY, name TEXT NOT NULL)""")

cursor.execute("Alter TABLE users ADD COLUMN phone TEXT")

users = [("Prabhat", "1234567890"), ("Bipin", "0987654321"), ("Bijay", "5678901234")]

cursor.executemany("INSERT INTO users (name, phone) VALUES (?, ?)", users)
cursor.execute("Select name, phone from users ORDER BY id")
for row in cursor.fetchall():
    print(row)
conn.commit()
if conn:
    print("Database connection successful!")
conn.close()