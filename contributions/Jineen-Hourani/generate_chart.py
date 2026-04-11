'''import matplotlib.pyplot as plt
import pandas as pd
import os

# 1. Create output directory if it doesn't exist
output_dir = 'output'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# 2. Setup the data
data = {
    'City': ['Amman', 'Irbid', 'Zarqa', 'Madaba', 'Salt', 'Aqaba'],
    'Revenue': [15719.0, 7250.5, 4850.2, 4700.8, 4480.0, 4150.5]
}
df = pd.DataFrame(data)
df = df.sort_values('Revenue', ascending=True)

# 3. Define colors (Highlighting Amman)
colors = ["#4db6ac" if city != 'Amman' else "#ff0357" for city in df['City']]

# 4. Create the plot
fig, ax = plt.subplots(figsize=(12, 7))

# Plotting
bars = ax.barh(df['City'], df['Revenue'], color=colors)

# 5. Add clean data labels (Simplified to k JOD)
for bar in bars:
    width = bar.get_width()
    # Adding a single clean label: 15.7k JOD
    label = f' {width/1000:.1f}k JOD'
    ax.text(width + 100, # Added a bit more padding
            bar.get_y() + bar.get_height()/2, 
            label, 
            va='center', 
            fontsize=11, 
            fontweight='bold', 
            color='#37474f')

# 6. Styling & Titles (Updated Period)
ax.set_title('Amman Dominates Market Revenue with 15.7k JOD (Jan 2024 – Jun 2025)', 
             fontsize=16, pad=25, fontweight='bold', color='#263238')
ax.set_xlabel('Total Revenue (JOD)', fontsize=12, labelpad=10)
ax.set_ylabel('City', fontsize=12, labelpad=10)

# 7. Professional Cleanup
ax.grid(False)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#cfd8dc') # Soften the axis lines
ax.spines['bottom'].set_color('#cfd8dc')

# 8. Save and Close (No pop-up window)
plt.tight_layout()
save_path = os.path.join(output_dir, 'kpi3_revenue_by_city.png')
plt.savefig(save_path, dpi=150, bbox_inches='tight')
print(f"Chart successfully saved to: {save_path}")
plt.close() '''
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
        # Group by city and sum the line_total to get total revenue per city
        city_revenue = df.groupby('city')['line_total'].sum().reset_index()
        city_revenue.columns = ['City', 'Revenue'] # Rename for the chart logic
        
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