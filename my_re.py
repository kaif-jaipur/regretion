import csv
import re
pattern=r"[pP]ython"
with open("hacker_news.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)   # store all rows first
    
    # Now you can reuse rows
    count=0
    for row in rows:
        title = row["title"]
        if re.search(pattern, title):
            count += 1

# print(count)
print(rows[0])


