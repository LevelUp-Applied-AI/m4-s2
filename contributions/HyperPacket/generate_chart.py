import matplotlib.pyplot as plt

# Revenue by city — Amman Digital Market (completed orders, "Unknown" city excluded)
data = {
    "Aqaba":  4198.00,
    "Salt":   4401.25,
    "Madaba": 4623.75,
    "Zarqa":  4812.00,
    "Irbid":  7250.50,
    "Amman":  15732.50,
}

cities  = list(data.keys())
revenue = list(data.values())

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(cities, revenue, color="#1f77b4", height=0.6)

# Value labels at the end of each bar
for bar, val in zip(bars, revenue):
    ax.text(
        bar.get_width() + 150,
        bar.get_y() + bar.get_height() / 2,
        f"{val:,.0f} JOD",
        va="center",
        ha="left",
        fontsize=9.5,
        color="#333333",
    )

ax.set_xlabel("Total Revenue (JOD)", fontsize=11)
ax.set_ylabel("City", fontsize=11)
ax.set_title("Amman Dominates Market Revenue by a Wide Margin", fontsize=13, fontweight="bold", pad=12)

ax.set_xlim(0, 19000)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{int(x):,}"))
ax.grid(axis="x", color="#e0e0e0", linewidth=0.8, zorder=0)
ax.tick_params(axis="y", length=0)

plt.tight_layout()
fig.savefig("chart.png", dpi=150, bbox_inches="tight")
print("chart.png saved.")
