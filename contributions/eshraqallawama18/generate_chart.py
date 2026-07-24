import pandas as pd
import matplotlib.pyplot as plt


def generate_chart():

    data = {
        "Month": [
            "January",
            "February",
            "March"
        ],
        "Revenue (JOD)": [
            199,
            297.49,
            154.98
        ]
    }

    df = pd.DataFrame(data)

    plt.figure(figsize=(10, 6))

    plt.plot(
        df["Month"],
        df["Revenue (JOD)"],
        marker="o",
        linewidth=2
    )

    for month, revenue in zip(
        df["Month"],
        df["Revenue (JOD)"]
    ):
        plt.annotate(
            f"{revenue:.0f} JOD",
            (month, revenue),
            xytext=(0, 10),
            textcoords="offset points",
            ha="center"
        )

    plt.title(
        "Monthly Revenue Shows Changing Demand in Amman Digital Market"
    )

    plt.xlabel("Month")
    plt.ylabel("Revenue (JOD)")

    plt.tight_layout()

    plt.savefig(
        "chart.png",
        dpi=150,
        bbox_inches="tight"
    )


if __name__ == "__main__":
    generate_chart()