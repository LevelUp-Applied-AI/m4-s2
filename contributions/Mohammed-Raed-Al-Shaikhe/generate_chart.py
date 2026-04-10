import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sample data
data = {
    "Category": ["Electronics", "Clothing", "Home", "Beauty"],
    "Revenue": [15000, 9000, 7000, 5000]
}

df = pd.DataFrame(data)

# Sort
df = df.sort_values(by="Revenue", ascending=False)

# Plot
plt.figure(figsize=(8, 6))
sns.barplot(
    x="Category",
    y="Revenue",
    data=df,
    hue="Category",
    palette="colorblind",
    legend=False
)

# Title
plt.title("Electronics Dominates Revenue in the Amman Digital Market")

# Labels
plt.xlabel("Product Category")
plt.ylabel("Revenue (JOD)")

# Annotations
for index, row in df.iterrows():
    plt.text(index, row["Revenue"], str(row["Revenue"]), ha='center')

sns.despine()

# Save chart
plt.savefig("contributions/Mohammed-Raed-Al-Shaikhe/chart.png", dpi=150, bbox_inches='tight')

plt.close()