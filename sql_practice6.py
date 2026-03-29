import sqlite3
conn=sqlite3.connect("text.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users(id  INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,age INTEGER)")
cursor.execute("INSERT INTO users (name,age)VALUES(?,?)",("HONEY",24))
cursor.execute("INSERT INTO users (name,age)VALUES(?,?)",("ARIK",25))
cursor.execute("SELECT * FROM users")
print(cursor.fetchall())
conn.commit()
conn.close()

