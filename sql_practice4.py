import sqlite3

conn = sqlite3.connect('test.db')
cursor = conn.cursor()

# Create table with AUTOINCREMENT
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER
)
""")

# Insert data (NO need to give id)
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Harika", 24))
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Ravi", 25))

# Fetch data
cursor.execute("SELECT * FROM users")
print(cursor.fetchall())

conn.commit()
conn.close()