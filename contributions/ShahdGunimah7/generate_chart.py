import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Month": [
        "2024-01", "2024-02", "2024-03", "2024-04", "2024-05", "2024-06",
        "2024-07", "2024-08", "2024-09", "2024-10", "2024-11", "2024-12",
        "2025-01", "2025-02", "2025-03", "2025-04", "2025-05", "2025-06"
    ],
    "Revenue": [
        2950, 2150, 2380, 2450, 2600, 2210,
        2720, 2480, 2460, 2460, 2450, 2520,
        2410, 2400, 4300, 2610, 2020, 5080
    ]
}

df = pd.DataFrame(data)
df["Month"] = pd.to_datetime(df["Month"])

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(df["Month"], df["Revenue"], marker="o", linewidth=2)

ax.set_title("Revenue stays steady, then jumps sharply in 2025")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (JOD)")

ax.grid(axis="y", alpha=0.25)

max_idx = df["Revenue"].idxmax()
max_x = df.loc[max_idx, "Month"]
max_y = df.loc[max_idx, "Revenue"]

ax.scatter(max_x, max_y, s=80, zorder=5)

ax.annotate(
    "Highest revenue",
    xy=(max_x, max_y),
    xytext=(0, 12),
    textcoords="offset points",
    ha="center"
)

plt.xticks(rotation=45)
plt.tight_layout()

fig.savefig("chart.png", dpi=150, bbox_inches="tight")