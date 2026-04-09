from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT_DIR = Path.cwd()
DATA_DIR = ROOT_DIR / "data"
OUT_DIR = ROOT_DIR / "contributions" / "momenalhamza"
OUT_DIR.mkdir(parents=True, exist_ok=True)

orders = pd.read_csv(DATA_DIR / "orders.csv")

orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")
orders = orders.dropna(subset=["order_date"])

orders = orders[orders["order_status"].isin(["completed", "cancelled"])].copy()

orders["month"] = orders["order_date"].dt.to_period("M").astype(str)

monthly_status = (
    orders.groupby(["month", "order_status"])
    .size()
    .unstack(fill_value=0)
    .sort_index()
)


monthly_status = monthly_status.tail(12)

fig, ax = plt.subplots(figsize=(15, 5))

monthly_status[["completed", "cancelled"]].plot(
    kind="bar",
    ax=ax
)

ax.set_title("Completed vs Cancelled Orders (Last 12 Months)")
ax.set_xlabel("Month")
ax.set_ylabel("Number of Orders")
plt.xticks(rotation=45)

# 👇 نخلي الأرقام أصغر وأخف
for container in ax.containers:
    ax.bar_label(container, padding=2, fontsize=7)

plt.tight_layout()
plt.savefig(OUT_DIR / "chart.png", dpi=150, bbox_inches="tight")
plt.close()

print("Chart improved and saved.")