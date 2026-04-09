import matplotlib.pyplot as plt
import pandas as pd

data = {
    'Sector': ['Fintech', 'E-commerce', 'SaaS', 'HealthTech', 'EdTech'],
    'Growth_Rate': [25, 40, 15, 10, 10]
}
df = pd.DataFrame(data).sort_values('Growth_Rate', ascending=True)

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(df['Sector'], df['Growth_Rate'], color='#2b7bba')

ax.set_title('التجارة الإلكترونية هي المحرك الأكبر للنمو الرقمي في عمان (2025)', 
             fontsize=14, pad=20, fontweight='bold')

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.set_xlabel('معدل النمو السنوي (%)')


fig.savefig('chart.png', dpi=150, bbox_inches='tight')
print("save the chart.png")