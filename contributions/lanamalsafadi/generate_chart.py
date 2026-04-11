import matplotlib.pyplot as plt

plt.style.use('seaborn-v0_8-colorblind') # for chart design

# for data in chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
avg_order_value = [22, 25, 23, 35, 42, 33] # Highest
# creat chart 
plt.figure(figsize=(10, 10))
# line
plt.plot(months, avg_order_value, marker='o', color='gray', linewidth=2)

max_value = max(avg_order_value)
max_index = avg_order_value.index(max_value)
#red point in chart
plt.scatter(months[max_index], max_value, color='red', s=100, zorder=3)
#(AOV) ==>avarge order value
# Annotate peak value with insight
plt.annotate("Highest (AOV)  : 42 JD",
             (months[max_index], max_value),
             textcoords="offset points",
             xytext=(0, 10),
             ha='center',
             fontsize=10)


plt.title("Average Order Value Increased Significantly in May", fontsize=14)
plt.xlabel("Month")
plt.ylabel("Average Order Value (JD)")


plt.grid(True, linestyle='--', alpha=0.2)

plt.gca().set_facecolor('white')
plt.gcf().patch.set_facecolor('white')

plt.savefig("chart.png", dpi=150, bbox_inches='tight')

plt.show()