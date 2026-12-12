"""Расчёты для исследования спроса на велосипеды."""

import numpy as np

from load_data import DAY_TYPES, PROJECT_DIR, load_data
from plots import plot_day_types, plot_distribution, plot_monthly, plot_riders


def total_rides(rows):
    return sum(row["cnt"] for row in rows)


def rides_by_month(rows):
    totals = {}
    for row in rows:
        month = row["dteday"][:7]  # Год и месяц из даты ГГГГ-ММ-ДД.
        totals[month] = totals.get(month, 0) + row["cnt"]
    return dict(sorted(totals.items()))


def mean_casual_share(rows):
    """Каждый день с поездками получает одинаковый вес."""
    shares = [100 * row["casual"] / row["cnt"] for row in rows if row["cnt"] > 0]
    return sum(shares) / len(shares) if shares else None


def day_type_summary(rows):
    groups = {}
    for row in rows:
        groups.setdefault(row["workingday"], []).append(row)

    summary = {}
    for day_type, days in groups.items():
        rides = total_rides(days)
        summary[day_type] = {
            "days": len(days),
            "rides": rides,
            "per_day": rides / len(days),
            "casual_share": mean_casual_share(days),
        }
    return summary


def number(value, digits=0):
    """Формат для отчёта, например 4 504,35."""
    if value is None:
        return "—"
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def compare_day_types(groups):
    """Сравниваем средние, потому что число дней в группах разное."""
    if 1 not in groups or 0 not in groups:
        return []
    work = groups[1]
    rest = groups[0]
    difference = work["per_day"] - rest["per_day"]
    lines = ["", f"Рабочий день минус нерабочий: {number(difference, 2)} поездки в день"]
    if rest["per_day"] > 0:
        percent = 100 * difference / rest["per_day"]
        lines.append(f"Разница относительно нерабочего дня: {number(percent, 2)} %")
    if work["casual_share"] is not None and rest["casual_share"] is not None:
        gap = rest["casual_share"] - work["casual_share"]
        lines.append(f"Доля без регистрации (нерабочий день минус рабочий): {number(gap, 2)} п. п.")
    return lines


def compare_years(monthly):
    """Сравниваем один и тот же календарный месяц в соседних годах."""
    years = sorted({key[:4] for key in monthly})
    lines = []
    for year in years:
        months = [key for key in monthly if key[:4] == year]
        peak = max(months, key=monthly.get)
        total = sum(monthly[key] for key in months)
        lines.append(f"{year} | {number(total)} поездок | Максимум: {peak} ({number(monthly[peak])})")
        previous = str(int(year) - 1)
        compared = 0
        growth = 0
        for key in months:
            earlier = previous + key[4:]
            if earlier in monthly:
                compared += 1
                if monthly[key] > monthly[earlier]:
                    growth += 1
        if compared:
            lines.append(f"Месяцев с ростом в {year} году по сравнению с {previous}: {growth} из {compared}")
    return lines


def analysis_lines(rows, monthly, groups):
    total = total_rides(rows)
    leader = max(groups, key=lambda key: groups[key]["per_day"])
    peak_month = max(monthly, key=monthly.get)
    lines = [
        "CAPITAL BIKESHARE | Результаты",
        "",
        f"Строк данных (дней): {number(len(rows))}",
        f"Всего поездок: {number(total)}",
        f"Среднее число поездок в день: {number(total / len(rows), 2)}",
        f"Лидер по среднему числу поездок в день: {DAY_TYPES[leader]} "
        f"({number(groups[leader]['per_day'], 2)})",
        f"Месяц с наибольшей суммой: {peak_month} ({number(monthly[peak_month])} поездок)",
        f"Средняя дневная доля поездок без регистрации: {number(mean_casual_share(rows), 2)} %",
        "",
        "Сравнение типов дня",
        "Тип дня | Дней | Всего поездок | Поездок в день | Средняя дневная доля без регистрации",
    ]
    for day_type in sorted(groups, reverse=True):
        group = groups[day_type]
        lines.append(
            f"{DAY_TYPES[day_type]} | {number(group['days'])} | {number(group['rides'])} | "
            f"{number(group['per_day'], 2)} | {number(group['casual_share'], 2)} %"
        )
    lines.extend(compare_day_types(groups))
    lines.extend(["", "Итоги по годам"])
    lines.extend(compare_years(monthly))
    lines.extend(["", "Поездки по месяцам", "Месяц | Всего поездок"])
    for month, rides in monthly.items():
        lines.append(f"{month} | {number(rides)}")
    return lines


def numpy_lines(rows):
    values = np.array([row["cnt"] for row in rows])
    mean_value = values.mean()
    above_average = values[values > mean_value]

    table = np.array([[row["casual"], row["registered"]] for row in rows])
    return [
        "",
        "NumPy",
        f"Форма массива cnt: {values.shape}",
        f"Среднее: {number(mean_value, 2)}",
        f"Максимум: {number(values.max())}",
        f"Дней строго выше среднего: {len(above_average)}",
        f"Форма таблицы (casual, registered): {table.shape}",
        "Первые три строки и два столбца:",
        str(table[:3, :2]),
    ]


def main():
    rows = load_data()
    monthly = rides_by_month(rows)
    groups = day_type_summary(rows)
    lines = analysis_lines(rows, monthly, groups)
    lines.extend(numpy_lines(rows))

    output = "\n".join(lines) + "\n"
    results_dir = PROJECT_DIR / "results"
    results_dir.mkdir(exist_ok=True)
    (results_dir / "answers.txt").write_text(output, encoding="utf-8")
    print(output, end="")

    charts_dir = PROJECT_DIR / "charts"
    charts_dir.mkdir(exist_ok=True)
    plot_monthly(monthly, charts_dir)
    plot_day_types(groups, charts_dir)
    plot_distribution(rows, charts_dir)
    plot_riders(rows, charts_dir)


if __name__ == "__main__":
    main()
