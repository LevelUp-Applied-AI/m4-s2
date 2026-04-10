import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats



def load_data(filepath):
   
    #  Load the dataset 
    df = pd.read_csv(filepath)
   
       
    #Data Cleaning 
    #Drop rows where study_hours_weekly is missing
    df = df.dropna(subset=['study_hours_weekly'])

    return df    

def plot_distributions(df):
    #
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(df['study_hours_weekly'], bins=40, kde=True, ax=ax, color="blue", alpha=0.6)

    #mean and median values 
    mean_val = df['study_hours_weekly'].mean()
    median_val = df['study_hours_weekly'].median()
    
    ax.axvline(mean_val, color='red', linestyle="--", linewidth=2, label=f"Mean = {mean_val:.2f}")
    ax.axvline(median_val, color='orange', linestyle="-.", linewidth=2, label=f"Median = {median_val:.2f}")

    #Labeling 
    ax.set_title(" Academic Balance: Weekly Study Hours ", fontsize=14, fontweight='bold')
    ax.set_xlabel("Weekly Study Hours")
    ax.set_ylabel("Number of Students" , fontsize=12)
    ax.legend()
    sns.despine()

    #Save the output 
    plt.tight_layout()
    save_path = "output/chart.png"
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    print(f"Chart saved successfully at: {save_path}")
def main():
     
     # Define directory and ensure it exists
     # Use dynamic path detection to avoid FileNotFoundError
     base_dir = os.path.dirname(os.path.abspath(__file__))

     file_path = os.path.join(base_dir, "student_performance.csv")

     os.makedirs("output", exist_ok=True)
    
     #  Load and profile the dataset
     df=load_data(file_path)
     print ("Data loaded and  cleaned successfully")
     #  Generate distribution plots
     plot_distributions(df)

if __name__ == "__main__":
    main()
