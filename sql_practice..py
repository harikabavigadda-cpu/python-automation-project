import sqlite3
conn=sqlite3.connect("test.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,age INTEGER)")
cursor.execute("INSERT INTO users(name,age)VALUES(?,?)",("Harika",24))
cursor.execute("SELECT *from users")
print(cursor.fetchall())
conn.commit()
conn.close()
