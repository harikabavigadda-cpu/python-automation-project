import sqlite3
conn=sqlite3.connect("text.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER, UNIQUE(name, age))")
cursor.execute("INSERT INTO users (name,age)VALUES(?,?)", ("harika",26))
cursor.execute("INSERT INTO users (name,age)VALUES(?,?)", ("haa",35))
conn.commit()
cursor.execute("SELECT * FROM users WHERE  age=35")
data=cursor.fetchall()
print(data)
conn.close()


