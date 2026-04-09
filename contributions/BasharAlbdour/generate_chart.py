import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import matplotlib.patches as mpatches
import numpy as np

df = pd.read_csv("full_data.csv")

df["order_date"] = pd.to_datetime(df["order_date"])
df["year_month"] = df["order_date"].dt.to_period("M")

monthly = df.groupby("year_month")["revenue"].sum().reset_index()

monthly["mom_growth_pct"] = monthly["revenue"].pct_change() * 100

monthly = monthly.dropna(subset=["mom_growth_pct"])

labels = monthly["year_month"].astype(str).tolist()
values = monthly["mom_growth_pct"].tolist()

mean_val = monthly["mom_growth_pct"].mean()
std_val = monthly["mom_growth_pct"].std()  # ddof=1 by default in pandas

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]

fig, ax = plt.subplots(figsize=(12, 7), dpi=300)

growth_color = "#009E73"  # Sea Green for positive growth
decline_color = "#D55E00"  # Vermillion for negative growth
bar_colors = [growth_color if v >= 0 else decline_color for v in values]

bars = ax.bar(labels, values, color=bar_colors, alpha=0.75, edgecolor="none", zorder=2)

ax.axhspan(
    mean_val - std_val, mean_val + std_val, color="#333333", alpha=0.08, zorder=0
)

ax.axhline(
    mean_val, color="#333333", linestyle="--", linewidth=1.5, alpha=0.5, zorder=1
)

ax.axhline(0, color="black", linewidth=0.8, zorder=1)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#cccccc")
ax.spines["bottom"].set_color("#cccccc")

ax.yaxis.set_major_formatter(mtick.PercentFormatter())
ax.yaxis.grid(True, linestyle=":", alpha=0.2, zorder=0)

ax.set_title(
    "Month-over-Month Revenue Growth rate",
    fontsize=18,
    fontweight="bold",
    pad=35,
    loc="center",
    color="#222222",
)
ax.set_ylabel(
    "Month-over-Month Growth (%)", fontsize=12, fontweight="bold", labelpad=10
)
plt.xticks(rotation=45, ha="right", fontsize=10, color="#444444")
plt.yticks(fontsize=10, color="#444444")

for bar in bars:
    yval = bar.get_height()
    offset = 2 if yval >= 0 else -6
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        yval + offset,
        f"{yval:.1f}%",
        ha="center",
        va="bottom" if yval >= 0 else "top",
        fontsize=9,
        fontweight="bold",
        color="#333333",
        zorder=10,
    )

growth_patch = mpatches.Patch(color=growth_color, alpha=0.75, label="Growth (MoM > 0)")
decline_patch = mpatches.Patch(
    color=decline_color, alpha=0.75, label="Decline (MoM < 0)"
)
mean_line_leg = plt.Line2D(
    [0], [0], color="#333333", linestyle="--", alpha=0.5, label=f"Mean: {mean_val:.1f}%"
)
std_band_leg = mpatches.Patch(
    color="#333333", alpha=0.1, label=f"1 Std Dev (±{std_val:.1f}%)"
)

ax.legend(
    handles=[growth_patch, decline_patch, mean_line_leg, std_band_leg],
    loc="upper left",
    frameon=False,
    fontsize=10,
)

plt.tight_layout()
plt.savefig("chart.png", dpi=150, bbox_inches="tight")
print("chart generated and saved as 'chart.png'")
