"""Чтение ежедневной статистики Capital Bikeshare."""

import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_DIR / "data" / "source.csv"

DAY_TYPES = {1: "Рабочий день", 0: "Выходной или праздник"}


def load_data(path=CSV_PATH):
    """Вернуть по одному словарю на каждую строку CSV."""
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as file:
        for record in csv.DictReader(file):
            rows.append({
                "dteday": record["dteday"],
                "workingday": int(record["workingday"]),
                "casual": int(record["casual"]),
                "registered": int(record["registered"]),
                "cnt": int(record["cnt"]),
            })
    if not rows:
        raise ValueError("CSV не содержит строк данных.")
    return rows
