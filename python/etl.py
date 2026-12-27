import csv


with open("clean/users_clean.csv") as f:
    rows = list(csv.DictReader(f))


hcm = []
for row in rows:
    if row["city"] == "HCM":
        hcm.append(row)       


with open("clean/hcm_users.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "city"])
    writer.writeheader()      
    writer.writerows(hcm)      

print(f"Doc {len(rows)} dong, ghi {len(hcm)} dong")
