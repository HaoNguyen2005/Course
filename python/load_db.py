import csv
import sqlite3

conn = sqlite3.connect("clean/users.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT,
        city TEXT
    )
""")
try:
    with open("clean/api_users.csv") as f:
        for row in csv.DictReader(f):
            conn.execute(
                "INSERT OR REPLACE INTO users VALUES (?, ?, ?, ?)",
                (row["id"], row["name"], row["email"], row["city"]),
            )
    conn.commit()
except FileNotFoundError:
    print("Khong tim thay file CSV")
conn.commit() 
for r in conn.execute("SELECT name,city FROM users WHERE id <= 3"):
    print(r[0], r[1])
for r in conn.execute("SELECT COUNT(*) FROM users"):
    print(r)
try:
    with open("clean/api_users.csv") as f:
        ... 
except FileNotFoundError:
    print("File not found")
conn.close()
