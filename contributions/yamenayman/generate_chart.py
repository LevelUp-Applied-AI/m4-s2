import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Active_Users': [1200, 1450, 1600, 2100, 2400, 3100]
}
df = pd.DataFrame(data)

sns.set_theme(style="whitegrid")
colors = sns.color_palette("colorblind")

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.bar(df['Month'], df['Active_Users'], color=colors[0], width=0.6)

bars[-1].set_color(colors[3])

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.grid(axis='x') 
ax.yaxis.grid(True)

for bar in bars:
    val = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, val + 50, f'{val:,}', 
            ha='center', va='bottom', fontsize=10, fontweight='bold', color="black")

ax.set_title('Active Users  by June 2025', fontweight='bold')
ax.set_ylabel('Number of Active Users')
ax.set_xlabel('2025 ')

plt.tight_layout()
fig.savefig('chart.png', dpi=300)
plt.show()