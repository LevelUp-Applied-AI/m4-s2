import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path


def main() -> None:
    # Synthetic weekly average delivery times (minutes) before and after routing update.
    routes = ["North", "South", "East", "West", "Central"]
    before = [42, 38, 47, 44, 40]
    after = [35, 33, 39, 36, 34]

    improvements = [b - a for b, a in zip(before, after)]
    order = sorted(range(len(routes)), key=lambda i: improvements[i], reverse=True)

    sorted_routes = [routes[i] for i in order]
    sorted_improvements = [improvements[i] for i in order]

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(sorted_routes, sorted_improvements, color=plt.get_cmap("cividis")(0.65))
    ax.invert_yaxis()

    ax.set_title("Routing update cut delivery times by 6-8 minutes across all zones")
    ax.set_xlabel("Improvement in Average Delivery Time (minutes)")
    ax.set_ylabel("Delivery Zone")

    for bar, value in zip(bars, sorted_improvements):
        ax.text(
            bar.get_width() + 0.2,
            bar.get_y() + bar.get_height() / 2,
            f"{value:.0f} min",
            va="center",
            fontsize=10,
        )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    output_path = Path(__file__).with_name("chart.png")
    fig.savefig(output_path, dpi=150, bbox_inches="tight")


if __name__ == "__main__":
    main()
