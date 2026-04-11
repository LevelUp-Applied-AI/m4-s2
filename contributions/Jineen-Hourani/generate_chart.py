import matplotlib.pyplot as plt
import pandas as pd
import os

# 1. Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# 2. Create output directory relative to the script location
output_dir = os.path.join(script_dir, 'output')
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# 3. Setup the data path relative to the script location
csv_path = os.path.join(script_dir, 'amman_market_data.csv')

if os.path.exists(csv_path):
    df = pd.read_csv(csv_path)
    
    # Clean column names
    df.columns = df.columns.str.strip()
    
    # Check for required columns: 'city' and 'line_total'
    if 'city' in df.columns and 'line_total' in df.columns:
        # --- NEW: Filter out 'Unknown' or empty city values for noise reduction ---
        df = df[df['city'].str.lower() != 'unknown']
        
        # Group by city and sum the line_total to get total revenue per city
        city_revenue = df.groupby('city')['line_total'].sum().reset_index()
        city_revenue.columns = ['City', 'Revenue'] 
        
        # Sort values for the chart
        df_plot = city_revenue.sort_values('Revenue', ascending=True)
    else:
        print(f"Error: Required columns not found. Available: {list(df.columns)}")
        exit()
else:
    print(f"Error: {csv_path} not found.")
    exit()

# 4. Define colors (Highlighting Amman)
colors = ["#4db6ac" if city != 'Amman' else "#ff0357" for city in df_plot['City']]

# 5. Create the plot
fig, ax = plt.subplots(figsize=(12, 7))
bars = ax.barh(df_plot['City'], df_plot['Revenue'], color=colors)

# 6. Add clean data labels
for bar in bars:
    width = bar.get_width()
    label = f' {width/1000:.1f}k JOD'
    ax.text(width + 100, 
            bar.get_y() + bar.get_height()/2, 
            label, 
            va='center', 
            fontsize=11, 
            fontweight='bold', 
            color='#37474f')

# 7. Styling & Titles
ax.set_title('Amman Dominates Market Revenue with 15.7k JOD (Jan 2024 – Jun 2025)', 
             fontsize=16, pad=25, fontweight='bold', color='#263238')
ax.set_xlabel('Total Revenue (JOD)', fontsize=12, labelpad=10)
ax.set_ylabel('City', fontsize=12, labelpad=10)

# 8. Professional Cleanup
ax.grid(False)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#cfd8dc')
ax.spines['bottom'].set_color('#cfd8dc')

# 9. Save and Close
plt.tight_layout()
save_path = os.path.join(output_dir, 'kpi3_revenue_by_city.png')
plt.savefig(save_path, dpi=150, bbox_inches='tight')
print(f"Chart successfully saved to: {save_path}")
plt.close()