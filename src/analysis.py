"""Расчёты для исследования спроса на велосипеды."""

from load_data import DAY_TYPES, PROJECT_DIR, load_data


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
