import pandas as pd 
import matplotlib.pyplot as plt
data ={
    "months": ["January", "February", "March", "April", "May", "June"],
    "revenue":[200,300,250,400,350,500]

}
df = pd.DataFrame(data)
print(df)
plt.figure(figsize=(10,6))
plt.plot(df["months"], df["revenue"], marker='o')
plt.title("Revenue Increased Over 6 Months")
plt.text ("June", 500, "Highest Revenue", fontsize=9, ha='center', va='bottom')
plt.xlabel("Months")
plt.ylabel("Revenue ($)")
plt.grid()
plt.savefig('chart.png', dpi=150, bbox_inches='tight')
plt.show()
