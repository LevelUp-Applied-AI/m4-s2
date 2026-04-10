import matplotlib.pyplot as plt
import numpy as np

countries = ['Amman', 'Madaba', 'Irbid']
users = [50, 30, 20]
revenue = [70, 40, 10]

y = np.arange(len(countries))

fig, ax = plt.subplots(figsize=(10,5))


ax.barh(y - 0.2, users, height=0.4, label='Users', color="#7d2a9d")
ax.barh(y + 0.2, revenue, height=0.4, label='Revenue', color="#f47c61")

ax.set_yticks(y)
ax.set_yticklabels(countries)
ax.set_xlabel('Value (Index)')


ax.set_title('Revenue Outpaces User Growth in Amman and Madaba')


ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)


for i in range(len(countries)):
    ax.text(users[i] + 1, y[i] - 0.2, str(users[i]), va='center')
    ax.text(revenue[i] + 1, y[i] + 0.2, str(revenue[i]), va='center')


ax.annotate(
    'Largest gap',
    xy=(70, 0.2),
    xytext=(55, 1),
    arrowprops=dict(arrowstyle='->')
)


ax.legend()


plt.savefig('chart.png', dpi=150, bbox_inches='tight')
plt.close()