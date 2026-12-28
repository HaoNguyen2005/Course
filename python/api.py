import csv
import requests

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url, timeout=10)
response.raise_for_status()
users = response.json()

rows = []
for u in users:
    rows.append({"id": u["id"], "name": u["name"], "email": u["email"], "city": u["address"]["city"]})

with open("clean/api_users.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "email", "city"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Da ghi {len(rows)} dong")