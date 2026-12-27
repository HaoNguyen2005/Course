import csv

with open("clean/dirty.csv") as f:
    rows = list(csv.DictReader(f))

seen = set()         
good = []
duplication = 0
same = 0

for row in rows:
    if row["name"] == "" or row["city"] == "":
        duplication += 1
    elif row["id"] in seen:
        same += 1
    else:
        seen.add(row["id"])
        good.append(row)

print(f"Tong {len(rows)}, sach {len(good)}, thieu {duplication}, trung {same}")

with open("clean/good_users.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "city"])
    writer.writeheader()
    writer.writerows(good)