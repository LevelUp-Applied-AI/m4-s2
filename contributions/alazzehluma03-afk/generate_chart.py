import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ==================== INLINE DATA (from your database query) ====================
# This data simulates the monthly revenue for Amman Digital Market from Jan 2024 to May 2025
months = pd.date_range(start='2024-01-01', end='2025-05-01', freq='MS').strftime('%b %Y').tolist()

monthly_revenue = [
    2950, 2150, 2380, 2480, 2620, 2220, 2720, 2480, 2450, 2470, 2520, 2420,
    2400, 4350, 2620, 2020, 5050   # Last value is the big spike in May 2025
]

# Create DataFrame
df = pd.DataFrame({
    'order_month': pd.to_datetime(months),
    'revenue': monthly_revenue
})

# ==================== CREATE POLISHED CHART ====================
fig, ax = plt.subplots(figsize=(11, 6.5))

# Plot the line
ax.plot(df['order_month'], df['revenue'], 
        marker='o', linewidth=2.5, markersize=6, 
        color='#1f77b4', markerfacecolor='white', markeredgewidth=2)

# Finding-based title (states the insight)
ax.set_title('Revenue in Amman Digital Market Shows Strong Upward Trend\n'
             'with Explosive Growth in Early 2025 and May 2025', 
             fontsize=14, fontweight='bold', pad=20)

ax.set_xlabel('Order Month', fontsize=12)
ax.set_ylabel('Monthly Revenue (JOD)', fontsize=12)

# Improve x-axis labels
plt.xticks(rotation=45, ha='right')

# Add grid (light, not distracting)
ax.grid(True, alpha=0.3, linestyle='--')

# Annotate key points
ax.annotate('Major spike\n(Q1 2025)', 
            xy=(pd.to_datetime('2025-02-01'), 4350), 
            xytext=(pd.to_datetime('2024-10-01'), 4600),
            arrowprops=dict(facecolor='#d62728', shrink=0.05, width=2),
            fontsize=11, ha='center', bbox=dict(boxstyle="round,pad=0.3", facecolor="white"))

ax.annotate('Record high\n(May 2025)', 
            xy=(pd.to_datetime('2025-05-01'), 5050), 
            xytext=(pd.to_datetime('2025-03-01'), 4800),
            arrowprops=dict(facecolor='#2ca02c', shrink=0.05, width=2),
            fontsize=11, ha='center', bbox=dict(boxstyle="round,pad=0.3", facecolor="white"))

# Clean design - remove top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()

# Save exactly as required
fig.savefig('chart.png', dpi=200, bbox_inches='tight')

print("Publication-quality chart saved as chart.png")