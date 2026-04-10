import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def main():
    base_path = Path("contributions/osamaharrab")
    data_path = base_path / "all_data.csv"
    output_path = base_path / "chart.png"

    df = pd.read_csv(data_path, encoding="latin1")

    df["OrderDate"] = pd.to_datetime(df["OrderDate"], errors="coerce")
    df["TotalAmount"] = pd.to_numeric(df["TotalAmount"], errors="coerce")

    df = df.dropna(subset=["OrderDate", "TotalAmount"])

    df["Month"] = df["OrderDate"].dt.to_period("M").astype(str)

    monthly_revenue = (
        df.groupby("Month")["TotalAmount"]
        .sum()
        .reset_index()
        .sort_values("Month")
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(monthly_revenue["Month"], monthly_revenue["TotalAmount"], marker="o")

    ax.set_title("Monthly Revenue Shows Clear Peaks and Slowdowns Over Time")
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue")
    ax.tick_params(axis="x", rotation=45)

    plt.tight_layout()
    fig.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(fig)

    print(f"Chart saved to: {output_path}")


if __name__ == "__main__":
    main()