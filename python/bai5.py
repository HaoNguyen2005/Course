import csv
count = 0
with open("clean/users_clean.csv") as f:
    for row in csv.DictReader(f):
        if(row['city'] == 'HCM'):
            print(row['name'], row['city'])
            count += 1
print(f"Number of users in HCM: {count}")