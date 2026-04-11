import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
 
# Data
months = [
    '2024-01', '2024-02', '2024-03', '2024-04', '2024-05', '2024-06',
    '2024-07', '2024-08', '2024-09', '2024-10', '2024-11', '2024-12',
    '2025-01', '2025-02', '2025-03', '2025-04', '2025-05', '2025-06'
]
 
revenue = [
    2430, 1680, 1650, 1790, 2000, 1650,
    1990, 1880, 1930, 2030, 1880, 1975,
    1850, 1850, 3440, 1970, 1395, 3750
]
 
# Peak indices
peak_march_2025 = months.index('2025-03')
peak_june_2025 = months.index('2025-06')
low_may_2025 = months.index('2025-05')
peak_jan_2024 = months.index('2024-01')
 
# Style
plt.style.use('seaborn-v0_8-whitegrid')
fig, ax = plt.subplots(figsize=(13, 7))
 
# Colorblind-safe blue
line_color = '#1f77b4'
peak_color = '#d62728'
low_color = '#ff7f0e'
annotation_bg = dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='gray', alpha=0.85)
 
x = np.arange(len(months))
 
# Plot line
ax.plot(x, revenue, color=line_color, linewidth=2, marker='o', markersize=6,
        markerfacecolor='white', markeredgewidth=2, markeredgecolor=line_color, zorder=3)
 
# Highlight peaks
for idx, label, color in [
    (peak_march_2025, f'Peak\n$3,440', peak_color),
    (peak_june_2025, f'Peak\n$3,750', peak_color),
]:
    ax.plot(x[idx], revenue[idx], 'o', color=color, markersize=11, zorder=5)
    ax.annotate(
        label,
        xy=(x[idx], revenue[idx]),
        xytext=(x[idx] - 0.6, revenue[idx] + 130),
        fontsize=9, color=color, fontweight='bold',
        bbox=annotation_bg,
        arrowprops=dict(arrowstyle='->', color=color, lw=1.4),
    )
 
# Highlight low
ax.plot(x[low_may_2025], revenue[low_may_2025], 'o', color=low_color, markersize=11, zorder=5)
ax.annotate(
    f'Drop\n$1,395',
    xy=(x[low_may_2025], revenue[low_may_2025]),
    xytext=(x[low_may_2025] - 1.2, revenue[low_may_2025] - 200),
    fontsize=9, color=low_color, fontweight='bold',
    bbox=annotation_bg,
    arrowprops=dict(arrowstyle='->', color=low_color, lw=1.4),
)
 
# Shade peak zone (2025-03 to 2025-06)
ax.axvspan(x[peak_march_2025] - 0.5, x[peak_june_2025] + 0.5,
           alpha=0.07, color=peak_color, label='High-activity zone')
 
# Axes
ax.set_xticks(x)
ax.set_xticklabels(months, rotation=45, ha='right', fontsize=9)
ax.set_xlabel('Month', fontsize=12, labelpad=8)
ax.set_ylabel('Revenue ($)', fontsize=12, labelpad=8)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda val, _: f'${int(val):,}'))
ax.set_ylim(1100, 4100)
 
# Title
ax.set_title('Monthly Revenue (Contain Peaks in March and June 2025 with May 2025 Drop)',
             fontsize=15, fontweight='bold', pad=16)
 
# Legend
ax.plot([], [], color=line_color, marker='o', label='Monthly Revenue')
ax.plot([], [], color=peak_color, marker='o', linestyle='None', label='Revenue Peak')
ax.plot([], [], color=low_color, marker='o', linestyle='None', label='Revenue Drop')
ax.legend(loc='upper left', fontsize=9, framealpha=0.9)
 
# Grid tweaks
ax.grid(True, which='major', linestyle='--', linewidth=0.5, alpha=0.6)
ax.set_axisbelow(True)
 
plt.tight_layout()
fig.savefig('chart.png', dpi=150, bbox_inches='tight')
print("Chart saved as chart.png")
plt.show()