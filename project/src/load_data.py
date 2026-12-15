import csv
from pathlib import Path

# Папка project находится на один уровень выше папки src.
folder = Path(__file__).resolve().parent.parent


def load_data():
    rows = []
    with open(folder / "data/source.csv", encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            for name in ["cnt", "casual", "registered", "workingday"]:
                row[name] = int(row[name])
            rows.append(row)
    return rows
