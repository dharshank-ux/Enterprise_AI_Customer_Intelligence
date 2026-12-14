import pandas as pd
from pathlib import Path
from datetime import datetime

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "segmented_customers.csv"
CLV_PATH = BASE_DIR / "reports" / "customer_lifetime_value.csv"
CHURN_PATH = BASE_DIR / "reports" / "churn_risk_analysis.csv"

REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = REPORT_DIR / "customer_insights_report.txt"

# Load reports
df = pd.read_csv(DATA_PATH)
clv_df = pd.read_csv(CLV_PATH)
churn_df = pd.read_csv(CHURN_PATH)

# Calculate insights
total_customers = len(df)
average_spend = df["monthly_spend"].mean()
total_revenue = df["monthly_spend"].sum()
churned_customers = (df["churn"] == 1).sum()
active_customers = (df["churn"] == 0).sum()

churn_rate = (churned_customers / total_customers) * 100

average_clv = clv_df["estimated_clv"].mean()
total_clv = clv_df["estimated_clv"].sum()

high_risk = (churn_df["churn_risk"] == "High Risk").sum()
medium_risk = (churn_df["churn_risk"] == "Medium Risk").sum()
low_risk = (churn_df["churn_risk"] == "Low Risk").sum()

top_customer = df.loc[df["monthly_spend"].idxmax()]

plan_analysis = df.groupby("plan")["monthly_spend"].mean()
top_plan = plan_analysis.idxmax()

segment_analysis = df.groupby("customer_segment")["monthly_spend"].mean()

# Generate report
report = f"""
=============================================
ENTERPRISE AI CUSTOMER INTELLIGENCE
CUSTOMER INSIGHTS REPORT
=============================================

Report Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

1. CUSTOMER OVERVIEW
---------------------------------------------
Total Customers       : {total_customers}
Active Customers      : {active_customers}
Churned Customers     : {churned_customers}
Churn Rate            : {churn_rate:.2f}%

2. REVENUE ANALYSIS
---------------------------------------------
Total Monthly Revenue : Rs. {total_revenue:.2f}
Average Monthly Spend : Rs. {average_spend:.2f}
Highest Spending Plan : {top_plan}

3. CUSTOMER LIFETIME VALUE
---------------------------------------------
Average CLV           : Rs. {average_clv:.2f}
Total Estimated CLV   : Rs. {total_clv:.2f}

4. CHURN RISK ANALYSIS
---------------------------------------------
High Risk Customers   : {high_risk}
Medium Risk Customers : {medium_risk}
Low Risk Customers    : {low_risk}

5. TOP VALUE CUSTOMER
---------------------------------------------
Customer ID           : {top_customer['customer_id']}
Customer Name         : {top_customer['name']}
Monthly Spend         : Rs. {top_customer['monthly_spend']:.2f}

6. SEGMENT ANALYSIS
---------------------------------------------
{segment_analysis.to_string()}

7. BUSINESS RECOMMENDATIONS
---------------------------------------------
1. Provide retention offers to high-risk customers.
2. Encourage Basic plan customers to upgrade.
3. Reward high-value Premium customers.
4. Improve customer engagement and satisfaction.
5. Monitor churn risk regularly.

=============================================
END OF CUSTOMER INSIGHTS REPORT
=============================================
"""

# Save report
with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    file.write(report)

print(report)

print("\nCustomer Insights Report Saved Successfully!")
print("Report Path:", OUTPUT_PATH)
print("\nCUSTOMER INSIGHTS REPORT COMPLETED!")