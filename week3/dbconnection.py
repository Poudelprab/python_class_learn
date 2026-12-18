import select
import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()
# cursor.execute("""CREATE TABLE IF NOT EXISTS users
#                   (id INTEGER PRIMARY KEY, name TEXT NOT NULL)""")

# cursor.execute("Alter TABLE users ADD COLUMN phone TEXT")

# users = [("Prabhat", "1234567890"), ("Bipin", "0987654321"), ("Bijay", "5678901234")]

# cursor.executemany("INSERT INTO users (name, phone) VALUES (?, ?)", users)
# cursor.execute("Select name, phone from users ORDER BY id")
# for row in cursor.fetchall():
#     print(row)

# sql = "select * from users where name = 'Prabhat'"
# cursor.execute(sql)
# result = cursor.fetchall()
# print(result)

# sql = "select * from users  order by name asc"
# cursor.execute(sql)
# result = cursor.fetchall()

# for row in result:
#     print(row)

# sql = ("UPDATE users SET phone = '1111111111' WHERE name = 'Prabhat'")

# cursor.execute(sql) 


#cursor.sql(" select * from users limit 5 offset 2")

cursor.execute(""" 
   create table if not exists orders
   (id INTEGER PRIMARY KEY, 
   user_id INTEGER not null references users(id), 
     total_cents INTEGER not null
     )
""")

cursor.execute("insert into orders (user_id, total_cents) " \
"select id , 2450 from users where name = 'Prabhat'")
cursor.execute("select * from orders")
row = cursor.fetchall()
print(row)
conn.commit()
# if conn:
#     print("Database connection successful!")
# conn.close()