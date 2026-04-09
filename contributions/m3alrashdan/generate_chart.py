import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker


DATA_DIR = '/home/mousa/Desktop/m4-s2/contributions/m3alrashdan/Data'

order_items = pd.read_csv(f'{DATA_DIR}/order_items.csv')
orders = pd.read_csv(f'{DATA_DIR}/orders.csv')
products = pd.read_csv(f'{DATA_DIR}/products.csv')

# Merge and filter completed orders only
merged = order_items.merge(products[['product_id', 'category']], on='product_id')
merged = merged.merge(orders[['order_id', 'order_date', 'order_status']], on='order_id')
merged = merged[merged['order_status'] == 'completed']
merged['order_date'] = pd.to_datetime(merged['order_date'])
merged['month'] = merged['order_date'].dt.to_period('M')

# Monthly revenue by category
monthly = merged.groupby(['month', 'category'])['item_total'].sum().reset_index()
monthly['month_dt'] = monthly['month'].dt.to_timestamp()

# Focus on top 4 categories by total revenue
top_cats = ['Electronics', 'Automotive', 'Home & Kitchen', 'Sports']
monthly_top = monthly[monthly['category'].isin(top_cats)]

# Colorblind-safe palette (Wong 2011)
palette = {
    'Electronics':    '#0072B2',
    'Automotive':     '#E69F00',
    'Home & Kitchen': '#009E73',
    'Sports':         '#CC79A7',
}

fig, ax = plt.subplots(figsize=(11, 6))

for cat in top_cats:
    df_cat = monthly_top[monthly_top['category'] == cat].sort_values('month_dt')
    ax.plot(df_cat['month_dt'], df_cat['item_total'],
            label=cat, color=palette[cat], linewidth=2.2, marker='o', markersize=4)

# Annotate Electronics peak
elec = monthly_top[monthly_top['category'] == 'Electronics'].sort_values('month_dt')
peak_row = elec.loc[elec['item_total'].idxmax()]
ax.annotate(
    f"Peak: ${peak_row['item_total']/1000:.0f}K",
    xy=(peak_row['month_dt'], peak_row['item_total']),
    xytext=(10, 12), textcoords='offset points',
    fontsize=9, color=palette['Electronics'],
    arrowprops=dict(arrowstyle='->', color=palette['Electronics'], lw=1.2)
)

# Formatting
ax.set_title(
    'Electronics Dominates Revenue, but Automotive Shows Sharper Volatility',
    fontsize=13, fontweight='bold', pad=14
)
ax.set_xlabel('Month', fontsize=11)
ax.set_ylabel('Monthly Revenue (USD)', fontsize=11)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
ax.legend(title='Category', fontsize=10, title_fontsize=10, framealpha=0.9)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.grid(axis='y', linestyle='--', alpha=0.4)
fig.autofmt_xdate(rotation=30)
plt.tight_layout()
fig.savefig('chart.png', dpi=150, bbox_inches='tight')
print("chart.png saved.")