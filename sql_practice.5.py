import sqlite3
conn=sqlite3.connect("text.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,age INTEGER)")
cursor.execute("INSERT INTO users (name,age) VALUES (?,?)",("harika",21))
cursor.execute("INSERT INTO users (name,age)VALUES (?,?)", ("v", 29))
cursor.execute("INSERT INTO users  (name,age)VALUES (?,?)", ("ha", 20))
cursor.execute("INSERT INTO users  (name,age)VALUES(?,?)", ("rika", 11))
cursor.execute("INSERT INTO users  (name,age)VALUES(?,?)", ("ka", 31))
cursor.execute("INSERT INTO users (name,age)VALUES (?,?)", ("arik", 27))
cursor.execute("INSERT INTO users (name,age)VALUES (?,?)", ("honey", 27))
cursor.execute("SELECT * FROM users")
print(cursor.fetchall())
conn.commit()
conn.close()



