import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_polished_chart():
    # Load dataset
    df = pd.read_csv('sample_sales.csv')
    
    # Data processing
    df['revenue'] = df['quantity'] * df['unit_price']
    category_revenue = df.groupby('category')['revenue'].sum().sort_values(ascending=False).reset_index()

    # Create visualization
    plt.figure(figsize=(10, 6))
    sns.set_style("white")
    
    # Plot bars
    ax = sns.barplot(x='category', y='revenue', data=category_revenue, palette='viridis')

    # Aesthetic refinements
    plt.title('Total Revenue by Product Category', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Category', fontsize=12)
    plt.ylabel('Total Revenue (USD)', fontsize=12)
    sns.despine()

    # Add data annotations
    for p in ax.patches:
        ax.annotate(f'${p.get_height():,.0f}', 
                    (p.get_x() + p.get_width() / 2., p.get_height()), 
                    ha='center', va='center', 
                    xytext=(0, 9), 
                    textcoords='offset points',
                    fontsize=10, fontweight='bold')

    # Save output
    output_path = 'contributions/ramamathloni/chart.png'
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"Success: Chart saved at {output_path}")

if __name__ == "__main__":
    generate_polished_chart()