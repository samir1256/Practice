import sqlite3

conn = sqlite3.connect("student2.db")

cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER, grade TEXT
)
''')

cursor.execute("INSERT INTO students (name, age, grade) VALUES (?,?,?) ",('Ram',34,'UKG'))
conn.commit()

cursor.execute("SELECT *FROM students")
rows= cursor.fetchall()

for row in rows:
    print(row)

cursor.close
conn.close()
