# 22) Write a Python program to insert data into an SQLite3 database and fetch it. 

import sqlite3

# Connect to database
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

# Create table (if not exists)
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")

# Insert data
cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Rahul", 20))
cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Amit", 22))

# Save changes
conn.commit()

print("Data inserted successfully!\n")

# Fetch data
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

print("Student Records:")
for row in rows:
    print(row)

# Close connection
conn.close()