"""Tests the RULES only (no AI, no quota). Medium or High counts as scam."""
import csv

from rules import assess

rows = list(csv.DictReader(open("messages.csv", encoding="utf-8")))
right = 0
for row in rows:
    predicted = "genuine" if assess(row["message"])[0] == "Low" else "scam"
    if predicted == row["label"]:
        right += 1
    else:
        print("WRONG:", row["label"], "-", row["message"])
print(f"{right} of {len(rows)} correct")
