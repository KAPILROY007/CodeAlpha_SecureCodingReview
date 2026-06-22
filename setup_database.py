import sqlite3
from werkzeug.security import generate_password_hash

connection = sqlite3.connect("users.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    password TEXT
)
""")

username = "admin"
password = "admin123"
password_hash = generate_password_hash(password)

cursor.execute(
    """
    INSERT OR REPLACE INTO users (id, username, password_hash, password)
    VALUES (1, ?, ?, ?)
    """,
    (username, password_hash, password)
)

connection.commit()
connection.close()

print("Database created successfully.")
print("Demo username: admin")
print("Demo password: admin123")