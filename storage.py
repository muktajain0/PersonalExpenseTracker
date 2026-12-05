import csv
from pathlib import Path

CSV_FILE = Path(__file__).with_name("transactions.csv")

def save_data(transaction_date, transaction_type, category, amount):
    with CSV_FILE.open("a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([transaction_date, transaction_type, category, amount])

def read_data():
    try:
        with CSV_FILE.open("r", newline="", encoding="utf-8") as f:
            return [r for r in csv.reader(f) if len(r) == 4]
    except FileNotFoundError:
        return []

def write_all_data(data):
    with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(data)
