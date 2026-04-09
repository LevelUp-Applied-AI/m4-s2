import os
import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.patheffects as pe
from matplotlib.ticker import FuncFormatter
from matplotlib.gridspec import GridSpec


# ─────────────────────────────────────────────
# 1. LOAD DATA
# ─────────────────────────────────────────────
def load_data():
    # ── Points directly to your CSV — no matter where this script is run from ──
    full_path = r"C:\Users\intl\aispire\m4-i4-kpi-dashboard-AmerAlmajali-1\csv_output\full_data.csv"
    df = pd.read_csv(full_path)
    df["order_date"] = pd.to_datetime(df["order_date"])
    return df


def prepare_kpi(df):
    revenue_by_city = (
        df.dropna(subset=["city"])
        .groupby("city")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    return revenue_by_city


# ─────────────────────────────────────────────
# 2. DESIGN TOKENS
# ─────────────────────────────────────────────
# Dark editorial theme — refined, data-journalism grade
BG_MAIN = "#0F1117"  # near-black canvas
BG_CARD = "#161B27"  # slightly lighter card
BG_PLOT = "#1A2035"  # plot area
ACCENT = "#F4A425"  # warm gold — Amman highlight
ACCENT_SOFT = "#2A3550"  # muted blue-grey — other cities
GRID_COLOR = "#232D44"
TEXT_WHITE = "#F0F2F8"
TEXT_SILVER = "#9BA4BB"
TEXT_MUTED = "#5A6480"
DIVIDER = "#2A3550"

# Colorblind-safe: gold (safe across all CVD types) vs muted blue-slate
HIGHLIGHT = ACCENT  # Amman
BASE_COLOR = "#4A7FA5"  # other cities — safe blue


# ─────────────────────────────────────────────
# 3. PLOT
# ─────────────────────────────────────────────
def plot_revenue_by_city(city_df):
    city_df = city_df.sort_values("revenue", ascending=False).reset_index(drop=True)
    n = len(city_df)
    colors = [HIGHLIGHT if c == "Amman" else BASE_COLOR for c in city_df["city"]]

    amman_val = city_df.loc[city_df["city"] == "Amman", "revenue"].values[0]
    second_val = city_df["revenue"].iloc[1]
    second_city = city_df["city"].iloc[1]
    ratio = amman_val / second_val
    total_rev = city_df["revenue"].sum()
    amman_share = amman_val / total_rev * 100

    # ── Canvas ───────────────────────────────────────────────────────────
    fig = plt.figure(figsize=(15, 8.5), facecolor=BG_MAIN, dpi=180)

    # Layout: narrow left stat strip + wide chart area
    gs = GridSpec(
        1,
        2,
        figure=fig,
        left=0.01,
        right=0.97,
        top=0.88,
        bottom=0.13,
        wspace=0.03,
        width_ratios=[1, 4.8],
    )

    ax_stat = fig.add_subplot(gs[0])
    ax = fig.add_subplot(gs[1])

    for a in [ax_stat, ax]:
        a.set_facecolor(BG_CARD)
        for spine in a.spines.values():
            spine.set_visible(False)

    # ── LEFT STAT STRIP ──────────────────────────────────────────────────
    ax_stat.set_xlim(0, 1)
    ax_stat.set_ylim(0, 1)
    ax_stat.set_xticks([])
    ax_stat.set_yticks([])

    # KPI cards stacked
    stats = [
        ("AMMAN SHARE", f"{amman_share:.0f}%", "of total revenue"),
        ("DOMINANCE", f"{ratio:.1f}×", f"vs {second_city}"),
        ("TOTAL CITIES", f"{n}", "in dataset"),
        ("TOTAL REVENUE", f"{total_rev/1000:,.1f}K", "JOD"),
    ]
    card_h = 0.19
    card_gap = 0.035
    start_y = 0.92

    for i, (label, value, sub) in enumerate(stats):
        y = start_y - i * (card_h + card_gap)
        # card background
        rect = mpatches.FancyBboxPatch(
            (0.07, y - card_h),
            0.86,
            card_h,
            boxstyle="round,pad=0.02",
            facecolor=BG_PLOT,
            edgecolor=DIVIDER,
            linewidth=0.8,
            transform=ax_stat.transAxes,
            zorder=2,
        )
        ax_stat.add_patch(rect)

        # accent bar on left edge of card
        bar_rect = mpatches.FancyBboxPatch(
            (0.07, y - card_h),
            0.04,
            card_h,
            boxstyle="round,pad=0.005",
            facecolor=HIGHLIGHT if i == 0 else BASE_COLOR,
            edgecolor="none",
            transform=ax_stat.transAxes,
            zorder=3,
        )
        ax_stat.add_patch(bar_rect)

        ax_stat.text(
            0.19,
            y - card_h * 0.25,
            label,
            transform=ax_stat.transAxes,
            fontsize=7.5,
            color=TEXT_MUTED,
            fontweight="700",
            va="top",
            fontfamily="DejaVu Sans",
        )
        ax_stat.text(
            0.19,
            y - card_h * 0.58,
            value,
            transform=ax_stat.transAxes,
            fontsize=19,
            color=HIGHLIGHT if i == 0 else TEXT_WHITE,
            fontweight="900",
            va="center",
            fontfamily="DejaVu Sans",
        )
        ax_stat.text(
            0.19,
            y - card_h * 0.88,
            sub,
            transform=ax_stat.transAxes,
            fontsize=7.5,
            color=TEXT_SILVER,
            va="bottom",
            fontfamily="DejaVu Sans",
        )

    # ── MAIN CHART ────────────────────────────────────────────────────────
    ax.set_facecolor(BG_PLOT)
    x = np.arange(n)
    max_val = city_df["revenue"].max()

    # Background zebra bands
    for i in range(n):
        ax.axvspan(
            i - 0.5,
            i + 0.5,
            color="#1E2840" if i % 2 == 0 else BG_PLOT,
            zorder=0,
            alpha=0.5,
        )

    # Bars
    bars = ax.bar(
        x,
        city_df["revenue"],
        color=colors,
        width=0.55,
        zorder=3,
        linewidth=0,
        clip_on=False,
    )

    # Glossy top highlight on each bar
    for bar in bars:
        bx = bar.get_x()
        bh = bar.get_height()
        bw = bar.get_width()
        # top glow line
        ax.plot(
            [bx + 0.04, bx + bw - 0.04],
            [bh, bh],
            color="white",
            lw=2.5,
            alpha=0.35,
            zorder=5,
            solid_capstyle="round",
        )
        # inner gradient illusion — lighter strip at top
        grad_h = bh * 0.18
        grad = mpatches.FancyBboxPatch(
            (bx + 0.03, bh - grad_h),
            bw - 0.06,
            grad_h,
            boxstyle="square,pad=0",
            facecolor="white",
            alpha=0.07,
            edgecolor="none",
            zorder=4,
        )
        ax.add_patch(grad)

    # Horizontal grid
    ax.set_axisbelow(True)
    ax.yaxis.grid(True, color=GRID_COLOR, linestyle="-", linewidth=0.7, zorder=1)
    ax.xaxis.grid(False)

    # Value labels
    for i, (val, color) in enumerate(zip(city_df["revenue"], colors)):
        is_amman = color == HIGHLIGHT
        ax.text(
            i,
            val + max_val * 0.022,
            f"{val:,.0f}",
            ha="center",
            va="bottom",
            fontsize=11 if is_amman else 9.5,
            fontweight="900" if is_amman else "600",
            color=HIGHLIGHT if is_amman else TEXT_SILVER,
            fontfamily="DejaVu Sans",
            path_effects=(
                [pe.withStroke(linewidth=2, foreground=BG_PLOT)] if is_amman else []
            ),
        )

    # Share % below each bar
    for i, val in enumerate(city_df["revenue"]):
        share = val / total_rev * 100
        ax.text(
            i,
            -max_val * 0.07,
            f"{share:.0f}%",
            ha="center",
            va="top",
            fontsize=8.5,
            color=TEXT_MUTED,
            fontfamily="DejaVu Sans",
        )
    ax.text(
        -0.55,
        -max_val * 0.07,
        "share:",
        ha="left",
        va="top",
        fontsize=7.5,
        color=TEXT_MUTED,
        fontstyle="italic",
        fontfamily="DejaVu Sans",
    )

    # Annotation callout for Amman
    amman_y = amman_val
    ax.annotate(
        "",
        xy=(0, amman_y * 1.01),
        xytext=(2.0, amman_y * 1.18),
        arrowprops=dict(
            arrowstyle="-|>",
            lw=1.8,
            color=HIGHLIGHT,
            mutation_scale=14,
            connectionstyle="arc3,rad=-0.18",
        ),
        zorder=6,
    )
    callout_bg = mpatches.FancyBboxPatch(
        (2.05, amman_y * 1.13),
        1.85,
        amman_y * 0.13,
        boxstyle="round,pad=0.04",
        facecolor=BG_MAIN,
        edgecolor=HIGHLIGHT,
        linewidth=1.2,
        zorder=5,
        transform=ax.transData,
    )
    ax.add_patch(callout_bg)
    ax.text(
        2.98,
        amman_y * 1.195,
        f"{ratio:.1f}× revenue of {second_city}",
        ha="center",
        va="center",
        fontsize=10,
        fontweight="700",
        color=HIGHLIGHT,
        fontfamily="DejaVu Sans",
        zorder=6,
    )

    # Axes formatting
    ax.set_xticks(x)
    ax.set_xticklabels(
        city_df["city"],
        fontsize=12,
        color=TEXT_WHITE,
        fontweight="600",
        fontfamily="DejaVu Sans",
    )
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1_000:,.0f}K"))
    ax.tick_params(axis="y", labelsize=9.5, labelcolor=TEXT_SILVER, length=0)
    ax.tick_params(axis="x", length=0, pad=8)
    ax.set_ylabel(
        "Total Revenue (JOD '000)",
        fontsize=10.5,
        color=TEXT_SILVER,
        labelpad=12,
        fontfamily="DejaVu Sans",
    )

    ax.set_ylim(-max_val * 0.05, max_val * 1.38)
    ax.set_xlim(-0.6, n - 0.4)

    # Legend
    legend_handles = [
        mpatches.Patch(facecolor=HIGHLIGHT, label="Amman"),
        mpatches.Patch(facecolor=BASE_COLOR, label="Other cities"),
    ]
    ax.legend(
        handles=legend_handles,
        loc="upper right",
        frameon=False,
        fontsize=9.5,
        labelcolor=TEXT_SILVER,
        handlelength=1.2,
        handleheight=1.0,
    )

    # ── TITLE BLOCK ──────────────────────────────────────────────────────
    fig.text(
        0.01,
        0.975,
        "Amman Generates 2× More Revenue Than Any Other City",
        fontsize=18,
        fontweight="900",
        color=TEXT_WHITE,
        ha="left",
        va="top",
        fontfamily="DejaVu Sans",
    )

    fig.text(
        0.01,
        0.935,
        f"Revenue is heavily concentrated in Amman ({amman_share:.0f}% of total) — "
        f"outpacing {second_city} by {ratio:.1f}× and all other cities combined",
        fontsize=10.5,
        color=TEXT_SILVER,
        ha="left",
        va="top",
        fontfamily="DejaVu Sans",
    )

    # Gold accent line under title
    fig.add_artist(
        plt.Line2D(
            [0.01, 0.97],
            [0.908, 0.908],
            transform=fig.transFigure,
            color=HIGHLIGHT,
            linewidth=1.5,
            alpha=0.6,
        )
    )

    # KPI tag
    fig.text(
        0.97,
        0.975,
        "KPI 4",
        fontsize=11,
        fontweight="700",
        color=HIGHLIGHT,
        ha="right",
        va="top",
        fontfamily="DejaVu Sans",
    )

    # Source footnote
    fig.text(
        0.01,
        0.025,
        "Source: full_data.csv  ·  Revenue in Jordanian Dinar (JOD)  ·  Excludes cancelled orders & quantity > 100",
        fontsize=8,
        color=TEXT_MUTED,
        ha="left",
        fontfamily="DejaVu Sans",
    )

    # ── SAVE ─────────────────────────────────────────────────────────────
    out_path = r"C:\Users\intl\Downloads\chart.png"
    plt.savefig(out_path, dpi=180, bbox_inches="tight", facecolor=BG_MAIN)
    plt.close()
    print(f"Saved → {out_path}")


# ─────────────────────────────────────────────
# 4. MAIN
# ─────────────────────────────────────────────
def main():
    df = load_data()
    city_df = prepare_kpi(df)

    plot_revenue_by_city(city_df)


if __name__ == "__main__":
    main()
