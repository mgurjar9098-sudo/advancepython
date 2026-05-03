import sqlite3

# Connect to database (it will create if not exists)
conn = sqlite3.connect("student.db")

# Create cursor object
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")

print("Database and table created successfully!")

# Commit changes
conn.commit()

# Close connection
conn.close()