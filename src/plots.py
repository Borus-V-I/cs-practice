"""Четыре графика Matplotlib для одних и тех же ежедневных данных."""

import matplotlib

matplotlib.use("Agg")  # Сохранение PNG работает и без графического окна.
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from load_data import DAY_TYPES


COLORS = {1: "#147574", 0: "#B45B27"}


def thousands(value, position):
    return f"{value:,.0f}".replace(",", " ")


def new_chart(title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(9, 5), layout="constrained")
    ax.set_title(title, loc="left", fontsize=17, fontweight="bold", pad=15)
    ax.set_xlabel(xlabel, labelpad=9)
    ax.set_ylabel(ylabel, labelpad=9)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.18)
    ax.yaxis.set_major_formatter(FuncFormatter(thousands))
    return fig, ax


def plot_monthly(monthly, output_dir):
    months = list(monthly)
    rides = list(monthly.values())
    fig, ax = new_chart("Сколько поездок совершали каждый месяц", "Месяц", "Поездки за месяц")
    ax.plot(months, rides, color=COLORS[1], marker="o", markersize=4, linewidth=2)
    ticks = sorted(set(months[::3] + [months[-1]]))
    ax.set_xticks(ticks, [month[5:] + "." + month[:4] for month in ticks], rotation=30)

    peak = max(monthly, key=monthly.get)
    ax.scatter(peak, monthly[peak], color=COLORS[0], zorder=3)
    label = f"{peak[5:]}.{peak[:4]} · {monthly[peak]:,}".replace(",", " ")
    ax.annotate(label, (peak, monthly[peak]), xytext=(0, 10), textcoords="offset points",
                ha="center", color="#80401E")
    ax.set_ylim(0, max(rides) * 1.17)
    fig.savefig(output_dir / "monthly.png", dpi=160)
    plt.close(fig)


def plot_day_types(groups, output_dir):
    keys = sorted(groups, reverse=True)
    means = [groups[key]["per_day"] for key in keys]
    fig, ax = new_chart("Сколько поездок приходится на один день",
                        "Тип дня", "Среднее число поездок в день")
    bars = ax.bar([DAY_TYPES[key] for key in keys], means,
                  color=[COLORS[key] for key in keys], width=0.58)
    labels = [f"{value:,.1f}".replace(",", " ").replace(".", ",") for value in means]
    ax.bar_label(bars, labels=labels, padding=6, fontsize=11)
    ax.set_ylim(0, max(1, max(means) * 1.16))
    fig.savefig(output_dir / "day_types.png", dpi=160)
    plt.close(fig)


def plot_distribution(rows, output_dir):
    rides = [row["cnt"] for row in rows]
    mean = sum(rides) / len(rides)
    fig, ax = new_chart("Как распределено дневное число поездок", "Поездки за день", "Число дней")
    bins = range(0, max(rides) + 501, 500)
    ax.hist(rides, bins=bins, color=COLORS[1], edgecolor="white")
    ax.axvline(mean, color=COLORS[0], linestyle="--", linewidth=2,
               label="Среднее за день")
    ax.legend(frameon=False)
    ax.xaxis.set_major_formatter(FuncFormatter(thousands))
    fig.savefig(output_dir / "distribution.png", dpi=160)
    plt.close(fig)


def plot_riders(rows, output_dir):
    fig, ax = new_chart("Поездки двух групп пользователей за один день",
                        "Поездки без регистрации", "Поездки с регистрацией")
    for day_type, label in DAY_TYPES.items():
        days = [row for row in rows if row["workingday"] == day_type]
        ax.scatter([row["casual"] for row in days], [row["registered"] for row in days],
                   s=17, alpha=0.56, color=COLORS[day_type], linewidths=0, label=label)
    ax.legend(frameon=False)
    ax.set_xlim(left=0)
    ax.set_ylim(bottom=0)
    ax.xaxis.set_major_formatter(FuncFormatter(thousands))
    fig.savefig(output_dir / "riders.png", dpi=160)
    plt.close(fig)
