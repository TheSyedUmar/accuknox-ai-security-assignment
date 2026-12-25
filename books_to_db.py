import requests
import sqlite3

url = "https://openlibrary.org/subjects/cybersecurity.json?limit=5"
response = requests.get(url, timeout=10)

if response.status_code != 200:
    print("Could not fetch data from Open Library.")
    exit()

data = response.json()
book_list = data.get("works", [])

db = sqlite3.connect("my_books.db")
cursor = db.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        year INTEGER,
        UNIQUE(title, author)
    )
""")

for item in book_list:
    title = item.get("title", "Unknown")
    authors = item.get("authors", [])
    author_name = authors[0]["name"] if authors else "Unknown"
    pub_year = item.get("first_publish_year")

    cursor.execute(
        "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
        (title, author_name, pub_year)
    )

db.commit()

print("\nBooks saved in database:")
for row in cursor.execute("SELECT title, author, year FROM books"):
    print(f"- {row[0]} by {row[1]} ({row[2]})")

db.close()
