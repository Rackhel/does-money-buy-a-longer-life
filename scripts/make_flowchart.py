"""Draw images/flowchart.png: the project pipeline.

Run from the project root:
    python scripts/make_flowchart.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parents[1] / "images" / "flowchart.png"
INK, INK2 = "#191919", "#666666"
DATA, STEP, QUESTION, OUTPUT = "#cce3fd", "#ffffff", "#fff1d6", "#d6f5ec"

fig, ax = plt.subplots(figsize=(9, 11.5))
ax.set_xlim(0, 100)
ax.set_ylim(0, 128)
ax.axis("off")


def box(x, y, w, h, title, sub="", fill=STEP):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=2.2",
                                facecolor=fill, edgecolor="#9c9c9c", linewidth=1.2))
    ax.text(x, y + (1.6 if sub else 0), title, ha="center", va="center", fontsize=11, color=INK, fontweight="bold")
    if sub:
        ax.text(x, y - 2.2, sub, ha="center", va="center", fontsize=8.6, color=INK2)


def arrow(x1, y1, x2, y2):
    ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.2, shrinkA=0, shrinkB=0))


# trunk
box(50, 121, 64, 9, "1. Fetch data", "scripts/fetch_data.py  ·  7 Our World in Data files", DATA)
box(50, 106, 64, 9, "2. Merge into one table", "country × year, 1950–2023  ·  data/processed/panel.csv", DATA)
box(50, 91, 64, 9, "3. Clean & check", "value checks, coverage, keep ≥ 1M people, Gapminder cross-check")
box(50, 76, 64, 9, "4. Transform", "log10(GDP), group by continent / year, reshape to trajectories")
for y in (116.5, 101.5, 86.5):
    arrow(50, y, 50, y - 6)

# analyses, two columns
left = [("Q1 Trend", "group means, continent gap"),
        ("Q2 Shape", "linear vs log vs log² + cross-validation"),
        ("Q3 Curve over time", "yearly fit + bootstrap intervals"),
        ("Q4 Within countries", "long differences 1960→2019")]
right = [("Q5 Beyond income", "multiple regression, residuals"),
         ("Q6 Trajectories", "k-means + silhouette score"),
         ("Stress test: COVID-19", "drop vs income, bootstrap r"),
         ("Taiwan in context", "actual vs income-expected")]
ys = [60, 49, 38, 27]
ax.plot([24, 76], [66.5, 66.5], color=INK2, lw=1.2)
arrow(50, 71.5, 50, 66.5)
for x, items in [(24, left), (76, right)]:
    arrow(x, 66.5, x, ys[0] + 4)
    for (t, s), y in zip(items, ys):
        box(x, y, 44, 8, t, s, QUESTION)
    for y1, y2 in zip(ys[:-1], ys[1:]):
        arrow(x, y1 - 4, x, y2 + 4)

# outputs
ax.plot([24, 76], [18.5, 18.5], color=INK2, lw=1.2)
for x in (24, 76):
    ax.plot([x, x], [23, 18.5], color=INK2, lw=1.2)
arrow(50, 18.5, 50, 14.5)
box(50, 10, 64, 9, "5. Export results", "data/processed/site_data.json", OUTPUT)
arrow(50, 5.5, 50, 3.2)
ax.text(50, 1.2, "→ GitHub Page (index.html) and notebook (notebook.html)", ha="center", va="center", fontsize=9.5, color=INK)

OUT.parent.mkdir(exist_ok=True)
fig.savefig(OUT, dpi=110, bbox_inches="tight", facecolor="white")
print(f"wrote {OUT}")
