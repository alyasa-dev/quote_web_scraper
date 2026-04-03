import os
import csv
import json

def save_to_json(data, filename):
    os.makedirs("output", exist_ok=True)

    filepath = os.path.join("output", filename)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4) 

def save_to_csv(data, filename):
    os.makedirs("output", exist_ok=True)

    filepath = os.path.join("output", filename)
    fieldnames = ["text", "author", "tags"]

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for item in data:
            row = item.copy()
            row['tags'] = ", ".join(item['tags'])
            writer.writerow(row)
