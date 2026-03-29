import sqlite3
conn=sqlite3.connect("text.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER,UNIQUE(name,age))")
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("HBH", 25))
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("HONEY", 26))
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("v", 67))
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("HOPE", 68))
cursor.execute("SELECT COUNT(*)FROM users WHERE age<68 ")
data=cursor.fetchone()[0]
print(data)
conn.commit()
conn.close()