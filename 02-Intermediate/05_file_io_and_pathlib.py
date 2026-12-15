"""Cross-platform directory handling, CSV reading/writing, and globbing with pathlib."""

import csv
from pathlib import Path

data_dir = Path("temp_data")
data_dir.mkdir(exist_ok=True)

csv_file = data_dir / "employees.csv"
rows = [
    ["Name", "Role", "Years"],
    ["Farhan", "Senior Engineer", 11],
    ["Sara", "Backend Developer", 6],
]

with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

print("--- Reading CSV ---")
with open(csv_file, mode="r", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(f"{row['Name']} -> {row['Role']} ({row['Years']} yrs)")

print("\n--- Directory Files ---")
for item in data_dir.glob("*.csv"):
    print(f"Found file: {item.name} ({item.stat().st_size} bytes)")

csv_file.unlink()
data_dir.rmdir()