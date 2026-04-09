"""Gallery Contribution — Amman Digital Market
Revenue Trend & MoM Growth: A Tale of Two Spikes
Generates chart.png independently.
Usage:
    python generate_chart.py
    DATABASE_URL env var optional — defaults to localhost:5432
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine


def connect_db():
    url = os.environ.get(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:postgres@localhost:5432/amman_market"
    )
    return create_engine(url)


def fetch_data(engine):
    orders = pd.read_sql(
        "SELECT * FROM orders WHERE status != 'cancelled'", engine
    )
    order_items = pd.read_sql(
        "SELECT * FROM order_items WHERE quantity <= 100", engine
    )
    products = pd.read_sql("SELECT product_id, unit_price FROM products", engine)

    orders["order_date"] = pd.to_datetime(orders["order_date"])

    items = order_items.merge(products, on="product_id")
    items["revenue"] = items["quantity"] * items["unit_price"]
    items = items.merge(orders[["order_id", "order_date"]], on="order_id")
    items["month"] = items["order_date"].dt.to_period("M")

    monthly = (
        items.groupby("month")["revenue"]
        .sum()
        .reset_index()
        .rename(columns={"revenue": "total_revenue"})
        .sort_values("month")
    )
    monthly["mom_growth"] = monthly["total_revenue"].pct_change() * 100
    monthly["month_str"]  = monthly["month"].astype(str)
    return monthly


def build_chart(monthly):
    sns.set_style("whitegrid")
    fig, axes = plt.subplots(2, 1, figsize=(12, 9))

    # ── Panel 1: Monthly Revenue — Line + Area ───────────────────────────────
    ax0 = axes[0]
    ax0.plot(
        monthly["month_str"], monthly["total_revenue"],
        color="#0072B2", linewidth=2.2, marker="o", markersize=5, zorder=3
    )
    ax0.fill_between(
        range(len(monthly)), monthly["total_revenue"],
        alpha=0.08, color="#0072B2"
    )

    for _, row in monthly[monthly["total_revenue"] > 4000].iterrows():
        ax0.annotate(
            f'{row["total_revenue"]:,.0f} JOD',
            xy=(row["month_str"], row["total_revenue"]),
            xytext=(0, 10), textcoords="offset points",
            ha="center", fontsize=8.5, color="#0072B2", fontweight="bold"
        )

    ax0.set_title(
        "Revenue Surged in Q1–Q2 2025, Nearly Doubling the 2024 Average",
        fontsize=13, fontweight="bold", pad=10
    )
    ax0.set_xlabel("Month", labelpad=6)
    ax0.set_ylabel("Total Revenue (JOD)", labelpad=6)
    ax0.tick_params(axis="x", rotation=45)
    ax0.yaxis.grid(True, linestyle="--", alpha=0.5)
    ax0.xaxis.grid(False)
    ax0.set_ylim(bottom=0)

    # ── Panel 2: MoM Growth — Line + Color Fill ──────────────────────────────
    mom = monthly.dropna(subset=["mom_growth"]).copy()
    x   = range(len(mom))
    y   = mom["mom_growth"].values
    ax1 = axes[1]

    ax1.plot(mom["month_str"], y, color="#333333", linewidth=1.8,
             marker="o", markersize=4.5, zorder=3)
    ax1.fill_between(x, y, 0, where=(y >= 0), interpolate=True,
                     color="#009E73", alpha=0.25, label="Positive")
    ax1.fill_between(x, y, 0, where=(y < 0),  interpolate=True,
                     color="#D55E00", alpha=0.25, label="Negative")
    ax1.axhline(0, color="black", linewidth=0.9, linestyle="--")

    for _, row in mom[mom["mom_growth"].abs() > 50].iterrows():
        ax1.annotate(
            f'{row["mom_growth"]:+.0f}%',
            xy=(row["month_str"], row["mom_growth"]),
            xytext=(0, 8 if row["mom_growth"] > 0 else -14),
            textcoords="offset points",
            ha="center", fontsize=8.5, fontweight="bold",
            color="#009E73" if row["mom_growth"] > 0 else "#D55E00"
        )

    ax1.set_title(
        "Growth Volatile but Accelerating — Two Outlier Months Drive the Trend",
        fontsize=13, fontweight="bold", pad=10
    )
    ax1.set_xlabel("Month", labelpad=6)
    ax1.set_ylabel("MoM Growth (%)", labelpad=6)
    ax1.tick_params(axis="x", rotation=45)
    ax1.yaxis.grid(True, linestyle="--", alpha=0.5)
    ax1.xaxis.grid(False)
    ax1.legend(fontsize=9, framealpha=0.5)

    plt.tight_layout(h_pad=3)
    plt.savefig("chart.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved chart.png")


def main():
    engine  = connect_db()
    monthly = fetch_data(engine)
    build_chart(monthly)


if __name__ == "__main__":
    main()