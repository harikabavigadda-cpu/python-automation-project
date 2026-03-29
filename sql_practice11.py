import sqlite3
conn=sqlite3.connect("text.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,age INTEGER,UNIQUE(name,age))")
cursor.execute("DELETE FROM users")
cursor.execute("INSERT INTO users(name,age)VALUES(?,?)",("HONEY",35))
cursor.execute("INSERT INTO users(name,age)VALUES(?,?)",("HO",55))
cursor.execute("INSERT INTO users(name,age)VALUES(?,?)", ("RB", 35))
cursor.execute("INSERT INTO users(name,age)VALUES(?,?)", ("Haa", 26))
cursor.execute("INSERT OR IGNORE INTO users (name, age) VALUES (?, ?)", ("HBH", 25))
conn.commit()
cursor.execute("SELECT * FROM users WHERE age IN (26,55,35 )")
data=cursor.fetchall()
print(data)







