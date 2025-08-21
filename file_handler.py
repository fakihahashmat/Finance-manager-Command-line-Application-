import json
import os

FILE_PATH = "transactions.json"


def save_to_json(transaction):
    """Add a new transaction to the JSON file."""
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as file:
            data = json.load(file)
    else:
        data = []

    data.append(transaction)

    with open(FILE_PATH, "w") as file:
        json.dump(data, file, indent=4)


def read_from_json():
    """Read all transactions from the JSON file."""
    if not os.path.exists(FILE_PATH):
        print("No transactions found in file.")
        return

    with open(FILE_PATH, "r") as file:
        data = json.load(file)

    if not data:
        print("No transactions found.")
    else:
        for t in data:
            print(f"{t['date']} | {t['type']} | Rs.{t['amount']} | {t['category']} | {t['description']}")

