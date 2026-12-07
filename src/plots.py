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
