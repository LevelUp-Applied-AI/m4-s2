import json
from pathlib import Path
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
data_path = BASE_DIR / "data.json"

with open(data_path, "r") as f:
    dataset = json.load(f)

months = [item["month"] for item in dataset["data"]]
revenues = [item["revenue"] for item in dataset["data"]]

fig, ax = plt.subplots(figsize=(8, 6))

ax.plot(months, revenues, marker="o")

ax.set_title("Monthly Revenue Increased More Than 5× Over 2024")

ax.set_xlabel("Month (2024)")
ax.set_ylabel(f"Revenue ({dataset['unit']})")

ax.tick_params(axis='x', rotation=45)
ax.grid(alpha=0.2)

# Annotate peak
max_rev = max(revenues)
max_index = revenues.index(max_rev)

ax.annotate(
    "Peak Revenue",
    xy=(months[max_index], max_rev),
    xytext=(months[max_index], max_rev - 200),
    arrowprops=dict()
)

fig.savefig("chart.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print("chart.png generated successfully!")
