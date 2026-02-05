# Customer Retention & Churn Analysis 📊
This project was developed for the **Future Interns Data Science & Analytics Task 2 (2026)**. It focuses on understanding customer behavior in a subscription-based model (Telco) to identify reasons for churn and propose actionable retention strategies.
## 🚀 Overview
Customer churn is a critical metric for subscription-based businesses. This project analyzes a dataset containing customer demographics, account information, and service usage to extract insights into why customers leave.
### Key Objectives
- Clean and organize subscription data.
- Analyze churn rates and retention trends.
- Identify key churn drivers (e.g., contract types, monthly charges).
- Present findings via a premium, responsive dashboard.
## 🛠️ Tech Stack
- **Languages**: Python (Analysis), HTML5/CSS3 (Dashboard)
- **Libraries**: Pandas, Seaborn, Matplotlib
- **Design**: Modern Glassmorphism CSS
## 📂 Project Structure
```text
churn_analysis/
├── telco_churn.csv         # Raw dataset
├── README.md               # Project documentation
├── scripts/
│   ├── data_collector.py   # Script to download the dataset
│   └── churn_analysis.py   # Main EDA and visualization script
└── dashboard/
    ├── index.html          # Interactive Dashboard
    ├── styles.css          # Premium Styling
    └── assets/             # Generated charts and JSON insights
```
## 🏃 How to Run
### 1. Prerequisites
Ensure you have Python 3 and the required libraries installed:
```bash
pip install pandas seaborn matplotlib requests
```
### 2. Run the Analysis
Execute the script to clean the data and generate visualizations:
```bash
python3 scripts/churn_analysis.py
```
This will update the `dashboard/assets/` folder with the latest charts.
### 3. View the Dashboard
Simply open `dashboard/index.html` in any modern web browser to view the interactive report.
## 💡 Key Insights
- **Churn Rate**: The overall churn rate is **26.6%**.
- **The 18-Month Threshold**: Churned customers typically stay for 18 months, while retained customers stay for ~38 months.
- **Contract Impact**: Month-to-month contracts are the highest risk group.
- **Top Driver**: High Monthly Charges and Fiber Optic service types are strongly correlated with churn.
## 📈 Strategic Recommendations
1. **Focus on the First 1.5 Years**: Implement aggressive retention efforts during the first 18 months of a customer's tenure.
2. **Contract Migration**: Incentivize users to move from month-to-month to annual plans.
3. **Loyalty Discounts**: Proactively offer discounts to high-value users before they reach the 18-month mark.
## 📤 How to Push to GitHub
1. **Initialize Git**:
   ```bash
   git init
   ```
2. **Add Files**:
   ```bash
   git add churn_analysis/
   ```
3. **Commit**:
   ```bash
   git commit -m "Initial commit: Churn Analysis Project Task 2"
   ```
4. **Link Remote Repository**:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   ```
5. **Push**:
   ```bash
   git push -u origin main
   ```
