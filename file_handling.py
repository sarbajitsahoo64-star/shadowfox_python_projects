# file_handling.py
# Task Level: Beginner - File Handling (CSV)

import csv
import os

# Input CSV file (download it beforehand and place it in the same folder)
INPUT_FILE = 'student_marks.csv'
OUTPUT_FILE = 'student_marks_with_totals.csv'

# 1. Open the file in read mode and read rows
with open(INPUT_FILE, mode='r', newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# 2. Determine the subject columns (assuming all columns except 'Name' and 'ID' are marks)
subject_cols = [col for col in rows[0].keys() if col not in ('Name', 'ID')]

# 3. Add total_marks and Average fields
for row in rows:
    total = sum(float(row[col]) for col in subject_cols)
    avg = total / len(subject_cols)
    row['total_marks'] = total
    row['Average'] = round(avg, 2)

# 4. Write to a new CSV file with the additional fields
fieldnames = list(rows[0].keys())
with open(OUTPUT_FILE, mode='w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f'Created {OUTPUT_FILE} with total_marks and Average columns.')
