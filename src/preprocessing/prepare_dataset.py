import csv
import pandas as pd

INPUT_FILE = "data/raw/ph_spam_marketing/text-messages.csv"
OUTPUT_FILE = "data/processed/cleaned_messages.csv"

records = []

with open(INPUT_FILE, newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        if len(row) != 5:
            continue

        category = row[3].strip().lower()
        message = row[4].strip()

        if not message or "<REDACTED>" in message:
            continue

        if category == "spam":
            label = "SPAM"
        elif category in ["gov", "notifs"]:
            label = "HAM"
        else:
            continue

        records.append({
            "text": message,
            "category": category,
            "label": label
        })

df = pd.DataFrame(records)

import os
os.makedirs("data/processed", exist_ok=True)

df.to_csv(OUTPUT_FILE, index=False)

print("Dataset preparation complete!")
print("Total usable messages:", len(df))
print("\nLabel distribution:")
print(df["label"].value_counts())
print("\nCategory distribution:")
print(df["category"].value_counts())
print("\nSaved to:", OUTPUT_FILE)
