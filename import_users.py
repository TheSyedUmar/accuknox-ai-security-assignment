import csv
import sqlite3

db = sqlite3.connect("users.db")
cursor = db.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE
    )
""")

with open("users.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row.get("name", "").strip()
        email = row.get("email", "").strip().lower()
        if name and email:
            cursor.execute(
                "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                (name, email)
            )

db.commit()

print("Users saved in DB:")
for row in cursor.execute("SELECT id, name, email FROM users"):
    print(f"- {row[1]} ({row[2]})")

db.close()
