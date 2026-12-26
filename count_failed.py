import csv
from collections import Counter

with open("sample.csv") as f:
    failed = Counter(
        row["Account"] for row in csv.DictReader(f)
        if row["EventID"] == "4625"
    )

for account, total in failed.most_common():
    if total >= 2:
        print(f"{account}: {total} failed logins")