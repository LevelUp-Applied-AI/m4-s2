import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def generate_polished_chart():
    # 1. Load data
    df = pd.read_csv('sample_sales.csv') # Path adjusted to repository structure
    
    # 2. Preprocess data
    df.columns = [col.strip().replace("'", "").lower() for col in df.columns]
    if 'revenue' not in df.columns:
        df['revenue'] = df['quantity'] * df['unit_price']
    
    # Aggregate data for the chart
    category_revenue = df.groupby('category')['revenue'].sum().sort_values(ascending=False).reset_index()

    # 3. Plotting with "Publication Quality" settings
    plt.figure(figsize=(10, 6))
    sns.set_style("white") # Clean background, no grid junk
    
    # Using a professional color palette
    ax = sns.barplot(x='category', y='revenue', data=category_revenue, palette='viridis')

    # 4. Refinement (The "Honors" touch)
    plt.title('Total Revenue by Product Category in 2024', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Product Category', fontsize=12)
    plt.ylabel('Total Revenue (USD)', fontsize=12)
    
    # Remove top and right borders (Spines)
    sns.despine()

    # Add data labels on top of bars
    for p in ax.patches:
        ax.annotate(f'${p.get_height():,.0f}', 
                    (p.get_x() + p.get_width() / 2., p.get_height()), 
                    ha = 'center', va = 'center', 
                    xytext = (0, 9), 
                    textcoords = 'offset points',
                    fontsize=10, fontweight='bold')

    # 5. Save with high resolution
    output_path = 'chart.png'
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"Chart saved successfully at {output_path}")

if __name__ == "__main__":
    generate_polished_chart()