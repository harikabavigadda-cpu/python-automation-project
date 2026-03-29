import sqlite3

conn = sqlite3.connect("test.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM users WHERE age = 30")
data = cursor.fetchall()

print(data)

conn.close()