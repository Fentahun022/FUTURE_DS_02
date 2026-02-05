import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import json
import os

# Set style
sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_PATH = os.path.join(PROJECT_ROOT, "telco_churn.csv")
ASSETS_PATH = os.path.join(PROJECT_ROOT, "dashboard", "assets", "")
os.makedirs(ASSETS_PATH, exist_ok=True)
os.makedirs(ASSETS_PATH, exist_ok=True)

def perform_analysis():
    # 1. Load Data
    df = pd.read_csv(DATA_PATH)
    
    # 2. Cleaning
    # Convert TotalCharges to numeric, handling errors
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df = df.dropna(subset=['TotalCharges']) # Dropping a few rows with missing TotalCharges
    
    # Map Churn to numeric for correlation
    df['Churn_Num'] = df['Churn'].map({'Yes': 1, 'No': 0})
    
    insights = {}
    
    # 3. Overall Churn Rate
    churn_rate = df['Churn_Num'].mean()
    insights['overall_churn_rate'] = f"{churn_rate:.1%}"
    
    # Visualization: Churn Distribution
    plt.figure()
    sns.countplot(x='Churn', data=df, palette='viridis')
    plt.title('Overall Churn Distribution')
    plt.savefig(ASSETS_PATH + 'churn_distribution.png')
    plt.close()

    # 4. Churn by Contract Type
    plt.figure()
    sns.barplot(x='Contract', y='Churn_Num', data=df, palette='magma')
    plt.title('Churn Rate by Contract Type')
    plt.ylabel('Churn Rate')
    plt.savefig(ASSETS_PATH + 'churn_by_contract.png')
    plt.close()
    
    # 5. Churn by Tenure
    plt.figure()
    sns.histplot(data=df, x='tenure', hue='Churn', kde=True, palette='coolwarm')
    plt.title('Tenure Distribution by Churn')
    plt.savefig(ASSETS_PATH + 'tenure_distribution.png')
    plt.close()
    
    # 6. Churn by Internet Service
    plt.figure()
    sns.barplot(x='InternetService', y='Churn_Num', data=df, palette='plasma')
    plt.title('Churn Rate by Internet Service')
    plt.savefig(ASSETS_PATH + 'churn_by_internet.png')
    plt.close()

    # 7. Correlation Analysis (Numeric only)
    numeric_df = df.select_dtypes(include=['float64', 'int64'])
    plt.figure(figsize=(12, 8))
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap')
    plt.savefig(ASSETS_PATH + 'correlation_heatmap.png')
    plt.close()

    # 8. Key Drivers (Simple top correlations)
    correlations = numeric_df.corr()['Churn_Num'].sort_values(ascending=False)
    insights['top_drivers'] = correlations.index[1:4].tolist() # Top 3 besides Churn_Num itself
    
    # Segment analysis for insights
    avg_tenure_churn = df[df['Churn'] == 'Yes']['tenure'].mean()
    avg_tenure_retain = df[df['Churn'] == 'No']['tenure'].mean()
    insights['avg_tenure_churn'] = f"{avg_tenure_churn:.1f} months"
    insights['avg_tenure_retain'] = f"{avg_tenure_retain:.1f} months"

    # Export insights to JSON
    with open('churn_analysis/dashboard/assets/insights.json', 'w') as f:
        json.dump(insights, f, indent=4)
    
    print("Analysis complete. Visualizations saved to assets/.")

if __name__ == "__main__":
    perform_analysis()
