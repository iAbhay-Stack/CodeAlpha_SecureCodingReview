import sqlite3

# Hardcoded credentials (Vulnerability)
USERNAME = "admin"
PASSWORD = "admin123"

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
username TEXT,
password TEXT
)
""")

cursor.execute("INSERT INTO users VALUES('admin','admin123')")
conn.commit()

username = input("Username: ")
password = input("Password: ")

# SQL Injection Vulnerability
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"

result = cursor.execute(query).fetchone()

if result:
    print("Login Successful")
else:
    print("Invalid Username or Password")

conn.close()