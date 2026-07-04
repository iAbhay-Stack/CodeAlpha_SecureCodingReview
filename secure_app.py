import sqlite3
import hashlib

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
username TEXT PRIMARY KEY,
password TEXT
)
""")

password = hashlib.sha256("admin123".encode()).hexdigest()

cursor.execute(
    "INSERT OR IGNORE INTO users VALUES (?, ?)",
    ("admin", password)
)

conn.commit()

username = input("Username: ").strip()
user_password = input("Password: ").strip()

hashed = hashlib.sha256(user_password.encode()).hexdigest()

try:
    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, hashed)
    )

    if cursor.fetchone():
        print("Login Successful")
    else:
        print("Invalid Credentials")

except sqlite3.Error:
    print("Database Error")

finally:
    conn.close()