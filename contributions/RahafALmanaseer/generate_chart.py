# generate_chart.py — Monthly Revenue Chart (Final Student Version)
# Clear and colorful chart for Amman Digital Market, Jan–Jun 2025

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Ensure output folder exists
os.makedirs("output", exist_ok=True)
sns.set_theme(style="whitegrid")

# ---------- Sample Monthly Revenue Data ----------
monthly_revenue = pd.DataFrame({
    "order_month": ["2025-01","2025-02","2025-03","2025-04","2025-05","2025-06"],
    "total_price": [2500, 2700, 5200, 3000, 2800, 5500]  # Revenue in JOD
})
monthly_revenue['order_month'] = pd.to_datetime(monthly_revenue['order_month'])

# Ensure all months Jan to Jun are included
all_months = pd.date_range(start="2025-01-01", end="2025-06-01", freq='MS')
monthly_full = pd.DataFrame({'order_month': all_months})
monthly_full = monthly_full.merge(monthly_revenue, on='order_month', how='left')
monthly_full['total_price'] = monthly_full['total_price'].fillna(0)

# ---------- Plot ----------
plt.figure(figsize=(12,6))


plt.plot(monthly_full['order_month'], monthly_full['total_price'], 
         color="#2E86AB", linewidth=2.5, marker='o', markersize=8, zorder=1)


for i, row in monthly_full.iterrows():
    
    plt.text(row['order_month'], row['total_price'] + 150, f"{row['total_price']:.0f} JOD",
             ha='center', va='bottom', fontsize=9, weight='bold', color='#333333')


max_val = monthly_full['total_price'].max()
min_val = monthly_full['total_price'].min()


max_row = monthly_full[monthly_full['total_price'] == max_val].iloc[0]
plt.scatter(max_row['order_month'], max_row['total_price'], color='green', s=150, edgecolors='white', zorder=2, label='Peak Revenue')

min_row = monthly_full[monthly_full['total_price'] == min_val].iloc[0]
plt.scatter(min_row['order_month'], min_row['total_price'], color='red', s=150, edgecolors='white', zorder=2, label='Lowest Point')


plt.xticks(
    ticks=monthly_full['order_month'],
    labels=monthly_full['order_month'].dt.strftime('%b'),
    rotation=45  
)


plt.title("Amman Digital Market — Monthly Revenue Analysis", fontsize=16, weight='bold', pad=20)
plt.ylabel("Revenue (JOD)", fontsize=12)
plt.grid(True, axis='y', linestyle='--', alpha=0.7)
plt.legend() 

plt.tight_layout()

# Title and labels
plt.title("Amman Digital Market — Monthly Revenue (Jan–Jun 2025)", fontsize=16, weight='bold')
plt.xlabel("Month", fontsize=12)
plt.ylabel("Revenue (JOD)", fontsize=12)
plt.ylim(0, monthly_full['total_price'].max() + 1000)  # add space for annotations

plt.tight_layout()
plt.grid(True, linestyle='--', alpha=0.5)

# Save chart
plt.savefig("output/monthly_revenue.png", dpi=150, bbox_inches='tight')
plt.show()

print("Final Monthly Revenue chart generated with clear points and JOD annotations in 'output/'")