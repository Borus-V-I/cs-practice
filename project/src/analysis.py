import matplotlib.pyplot as plt
import numpy as np
from load_data import load_data, folder


def total_rides(days):
    total = 0
    for day in days:
        total += day["cnt"]
    return total


def rides_by_month(days):
    monthly = {}
    for day in days:
        month = day["dteday"][:7]  # 2011-01-15 -> 2011-01
        if month not in monthly:
            monthly[month] = 0
        monthly[month] += day["cnt"]
    return monthly


def mean_share(days):
    # Сначала считаем процент за каждый день, потом среднее этих процентов.
    shares = []
    for day in days:
        if day["cnt"] > 0:
            shares.append(100 * day["casual"] / day["cnt"])
    if not shares:
        raise ValueError("В этой группе нет поездок")
    return sum(shares) / len(shares)


days = load_data()
if not days:
    raise ValueError("В файле нет данных")

total = total_rides(days)
monthly = rides_by_month(days)
months = sorted(monthly)

best_month = months[0]
for month in months:
    if monthly[month] > monthly[best_month]:
        best_month = month

workdays = []
days_off = []
for day in days:
    if day["workingday"] == 1:
        workdays.append(day)
    else:
        days_off.append(day)

if not workdays or not days_off:
    raise ValueError("Для сравнения нужны оба типа дней")

work_total = total_rides(workdays)
off_total = total_rides(days_off)
work_mean = work_total / len(workdays)
off_mean = off_total / len(days_off)

if work_mean > off_mean:
    leader = "рабочие дни"
elif work_mean < off_mean:
    leader = "выходные и праздники"
else:
    leader = "обе группы равны"

# NumPy. Одна строка таблицы соответствует одному дню.
values = np.array([day["cnt"] for day in days])
above_average = values[values > values.mean()]
table = np.array([[day["casual"], day["registered"]] for day in days])

answers = [
    f"Строк в файле без заголовка: {len(days)}",
    f"Всего поездок: {total}",
    f"В среднем за день: {total / len(days):.2f}",
    f"Самый загруженный месяц: {best_month} ({monthly[best_month]} поездок)",
    f"Средняя дневная доля поездок без регистрации: {mean_share(days):.2f} %",
    "",
    f"Рабочие дни (всего {len(workdays)}): {work_total} поездок, {work_mean:.2f} за день",
    f"Выходные и праздники (всего {len(days_off)}): {off_total} поездок, {off_mean:.2f} за день",
    f"Лидер по среднему числу поездок в день: {leader}",
    f"Разница между средними: {abs(work_mean - off_mean):.2f} поездки в день",
    f"Средняя дневная доля без регистрации в рабочие дни: {mean_share(workdays):.2f} %",
    f"В выходные и праздники: {mean_share(days_off):.2f} %",
    "",
    "Поездки по месяцам"
]
for month in months:
    answers.append(f"{month}  {monthly[month]}")

answers.append("\nNumPy")
answers.append(f"Форма массива: {values.shape}")
answers.append(f"Среднее: {values.mean():.2f}")
answers.append(f"Максимум за день: {values.max()}")
answers.append(f"Дней выше среднего: {len(above_average)}")
answers.append(f"Форма таблицы: {table.shape}")
answers.append("Первые три строки (casual, registered)")
answers.append(str(table[:3, :2]))

(folder / "results").mkdir(exist_ok=True)
with open(folder / "results/answers.txt", "w", encoding="utf-8") as file:
    for line in answers:
        print(line)
        print(line, file=file)

# Графики Matplotlib
charts = folder / "charts"
charts.mkdir(exist_ok=True)

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(months, [monthly[month] for month in months], marker="o")
ax.set_title("Поездки по месяцам")
ax.set_xlabel("Месяц")
ax.set_ylabel("Число поездок")
ax.tick_params(axis="x", labelrotation=90)
fig.savefig(charts / "monthly.png", dpi=160, bbox_inches="tight")
plt.close(fig)

fig, ax = plt.subplots()
ax.bar(["Рабочий день", "Выходной или праздник"], [work_mean, off_mean])
ax.set_title("Среднее число поездок в день")
ax.set_xlabel("Тип дня")
ax.set_ylabel("Поездок в день")
ax.set_ylim(bottom=0)
fig.savefig(charts / "day_types.png", dpi=160, bbox_inches="tight")
plt.close(fig)

fig, ax = plt.subplots()
ax.hist(values, bins=15, edgecolor="white")
ax.set_title("Распределение числа поездок за день")
ax.set_xlabel("Поездок за день")
ax.set_ylabel("Число дней")
fig.savefig(charts / "distribution.png", dpi=160, bbox_inches="tight")
plt.close(fig)

fig, ax = plt.subplots()
# Каждая точка показывает поездки двух групп за один день.
ax.scatter(table[:, 0], table[:, 1], s=10, alpha=0.6)
ax.set_title("Поездки за один день по группам пользователей")
ax.set_xlabel("Поездки без регистрации")
ax.set_ylabel("Поездки с регистрацией")
fig.savefig(charts / "riders.png", dpi=160, bbox_inches="tight")
plt.close(fig)
