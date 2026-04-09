import matplotlib.pyplot as plt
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
plt.close()