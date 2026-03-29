import sqlite3

conn = sqlite3.connect('test.db')
cursor = conn.cursor()

# 🔥 Force delete old table
cursor.execute("DROP TABLE IF EXISTS users")

# ✅ Create fresh table with correct PK
cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER
)
""")

# 🔥 Check structure
cursor.execute("PRAGMA table_info(users)")
print("Table Structure:", cursor.fetchall())

# Insert
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Harika", 24))

# Fetch
cursor.execute("SELECT * FROM users")
print("Data:", cursor.fetchall())

conn.commit()
conn.close()