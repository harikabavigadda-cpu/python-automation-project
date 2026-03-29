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

# Insert data
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Harika", 24))

# Fetch data
cursor.execute("SELECT * FROM users")
print(cursor.fetchall())
cursor.execute("DELETE FROM users")

conn.commit()
conn.close()