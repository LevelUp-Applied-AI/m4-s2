import matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr']
sales = [200, 300, 250, 400]

plt.figure(figsize=(8,6))

plt.plot(months, sales, marker='o')

plt.title("April Sales Surge Marks Strongest Growth After Steady Q1 Trend")

plt.xlabel("Month")
plt.ylabel("Sales ($)")

# إضافة annotation 
plt.annotate('Peak', xy=('Apr', 400), xytext=('Mar', 380),
             arrowprops=dict(facecolor='black', arrowstyle='->'))

# إزالة grid الزائد (اختياري)
plt.grid(True, linestyle='--', alpha=0.5)

plt.savefig('chart.png', dpi=150, bbox_inches='tight')
plt.close()