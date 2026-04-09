import matplotlib.pyplot as plt
import numpy as np

# Data
categories = ['Clothing', 'Electronics', 'Furniture']
actual = [140000, 165000, 125000]
target = [175000, 130000, 135000]

x = np.arange(len(categories))
width = 0.35

# Plot
plt.figure(figsize=(8,6))

plt.bar(x - width/2, actual, width, label='Actual Sales')
plt.bar(x + width/2, target, width, label='Target')

# Labels & title
plt.xlabel('Category')
plt.ylabel('Sales ($)')
plt.title('Electronics Outperformed Targets While Clothing Lagged Behind')

plt.xticks(x, categories)
plt.legend()

# Annotations
for i in range(len(categories)):
    plt.text(x[i] - width/2, actual[i] + 2000, f"{actual[i]//1000}K", ha='center')
    plt.text(x[i] + width/2, target[i] + 2000, f"{target[i]//1000}K", ha='center')

# Highlight insight
plt.annotate('Exceeded target',
             xy=(1, 165000),
             xytext=(1, 180000),
             arrowprops=dict(arrowstyle='->'))

# Save
plt.savefig('chart.png', dpi=150, bbox_inches='tight')
plt.show()