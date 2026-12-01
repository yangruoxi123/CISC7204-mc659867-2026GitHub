"""Reproduce the two annual endpoint figures from official Macao statistics."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "annual_endpoints.csv"
FIGURES = ROOT / "figures"
YEARS = (2019, 2025)
COUNTS = ("arrivals", "same_day", "overnight", "guests")
TEAL = "#146B70"
BLUE = "#38547A"
GRAY = "#A8BBC1"
INK = "#213740"
MUTED = "#526872"


def load_endpoints():
    with DATA.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if [int(row["year"]) for row in rows] != list(YEARS):
        raise ValueError("Expected annual rows for 2019 and 2025, in that order.")
    annual = {}
    for row in rows:
        values = {key: int(row[key]) for key in COUNTS}
        values["occupancy_pct"] = float(row["occupancy_pct"])
        if min(values[key] for key in COUNTS) <= 0:
            raise ValueError("Each annual count must be positive.")
        if values["arrivals"] != values["same_day"] + values["overnight"]:
            raise ValueError(f"Visitor categories do not sum to the total for {row['year']}.")
        if not 0 <= values["occupancy_pct"] <= 100:
            raise ValueError(f"Annual occupancy outside 0–100% for {row['year']}.")
        annual[int(row["year"])] = values
    return annual


def new_figure(title, subtitle):
    figure = plt.figure(figsize=(9.6, 5.2), facecolor="white")
    figure.text(.07, .91, title, fontsize=21, fontweight="bold", color=INK)
    figure.text(.07, .84, subtitle, fontsize=12, color=MUTED)
    return figure


def finish(figure, filename):
    figure.text(.07, .045, "Source: Macao Statistics and Census Service (DSEC).",
                fontsize=9.5, color=MUTED)
    figure.savefig(FIGURES / filename, dpi=160, facecolor="white")
    plt.close(figure)


def visitor_figure(annual):
    figure = new_figure("Same-day and overnight trips to Macao",
                        "Annual visitor trips in 2019 and 2025, millions")
    axis = figure.add_axes([.13, .23, .78, .45])
    for year, y in zip(YEARS, [1, 0]):
        left = 0
        for key, color in [("same_day", TEAL), ("overnight", BLUE)]:
            value = annual[year][key] / 1_000_000
            axis.barh(y, value, left=left, height=.54, color=color)
            axis.text(left + value / 2, y, f"{value:.2f}", color="white",
                      weight="bold", fontsize=15, ha="center", va="center")
            left += value
        axis.text(left + .55, y, f"{left:.2f}", va="center", fontsize=14, color=INK)
    axis.set_yticks([1, 0], [str(year) for year in YEARS], fontsize=12)
    axis.set_xlim(0, 45)
    axis.set_xticks([0, 10, 20, 30, 40])
    axis.set_ylim(-.55, 1.55)
    axis.legend(handles=[Patch(color=TEAL, label="Same-day trips"),
                         Patch(color=BLUE, label="Overnight trips")],
                loc="lower left", bbox_to_anchor=(0, 1.04), ncol=2,
                frameon=False, fontsize=11, borderaxespad=0)
    finish(figure, "visitor-trips.png")


def hotel_figure(annual):
    figure = new_figure("Hotel use in Macao", "Registrations and room occupancy measure different aspects of hotel demand.")
    panels = [
        ("guests", "Guest registrations (millions)", 1_000_000, 18, [0, 5, 10, 15], ".2f", ""),
        ("occupancy_pct", "Occupied guest rooms (%)", 1, 100, [0, 25, 50, 75, 100], ".1f", "%"),
    ]
    for x, (key, title, divisor, limit, ticks, precision, unit) in zip([.10, .58], panels):
        axis = figure.add_axes([x, .22, .34, .46])
        values = [annual[year][key] / divisor for year in YEARS]
        bars = axis.bar([str(year) for year in YEARS], values, width=.56,
                        color=[GRAY, TEAL])
        axis.bar_label(bars, labels=[f"{value:{precision}}{unit}" for value in values],
                       padding=4, fontsize=12, color=INK, weight="bold")
        axis.set_title(title, color=INK, loc="left", fontsize=13, pad=14)
        axis.set_ylim(0, limit)
        axis.set_yticks(ticks)
        axis.set_axisbelow(True)
        axis.grid(axis="y", linewidth=.7, color="#DCE5E7")
    finish(figure, "accommodation.png")


def main():
    annual = load_endpoints()
    FIGURES.mkdir(exist_ok=True)
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "axes.spines.top": False,
        "axes.spines.right": False, "axes.spines.left": False,
        "axes.edgecolor": "#889CA3", "xtick.color": MUTED, "ytick.color": MUTED,
        "xtick.major.size": 0, "ytick.major.size": 0, "xtick.major.pad": 7,
        "ytick.major.pad": 7,
    })
    visitor_figure(annual)
    hotel_figure(annual)
    print("2025 compared with 2019")
    for key in COUNTS:
        growth = 100 * (annual[2025][key] / annual[2019][key] - 1)
        print(f"{key:16s} {growth:+.2f}%")
    gap = annual[2025]["occupancy_pct"] - annual[2019]["occupancy_pct"]
    print(f"occupancy        {gap:+.1f} percentage points")
    for year in YEARS:
        share = 100 * annual[year]["same_day"] / annual[year]["arrivals"]
        print(f"same-day share in {year}: {share:.1f}%")


if __name__ == "__main__":
    main()
