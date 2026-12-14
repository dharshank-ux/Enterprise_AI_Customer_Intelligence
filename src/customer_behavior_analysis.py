import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "segmented_customers.csv"
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = REPORT_DIR / "customer_behavior_analysis.csv"

# Load customer data
df = pd.read_csv(DATA_PATH)

print("CUSTOMER BEHAVIOUR ANALYSIS")
print("=" * 45)

# 1. Overall customer statistics
print("\n1. OVERALL CUSTOMER STATISTICS")
print("Total Customers:", len(df))
print("Average Age:", round(df["age"].mean(), 2))
print("Average Monthly Spend:", round(df["monthly_spend"].mean(), 2))
print("Average Purchases:", round(df["total_purchases"].mean(), 2))
print("Average Tenure:", round(df["tenure_months"].mean(), 2), "months")

# 2. Spending by subscription plan
print("\n2. SPENDING BY PLAN")

plan_analysis = df.groupby("plan").agg(
    customer_count=("customer_id", "count"),
    average_spend=("monthly_spend", "mean"),
    total_revenue=("monthly_spend", "sum")
).round(2)

print(plan_analysis)

# 3. Customer behaviour by segment
print("\n3. CUSTOMER SEGMENT ANALYSIS")

segment_analysis = df.groupby("customer_segment").agg(
    customer_count=("customer_id", "count"),
    average_spend=("monthly_spend", "mean"),
    average_purchases=("total_purchases", "mean"),
    average_tenure=("tenure_months", "mean")
).round(2)

print(segment_analysis)

# 4. Churn analysis
print("\n4. CHURN ANALYSIS")

churn_analysis = df.groupby("churn").agg(
    customer_count=("customer_id", "count"),
    average_spend=("monthly_spend", "mean"),
    average_tenure=("tenure_months", "mean")
).round(2)

print(churn_analysis)

# 5. Most valuable customer
print("\n5. TOP SPENDING CUSTOMERS")

top_customers = df.nlargest(
    5, "monthly_spend"
)[["customer_id", "name", "plan", "monthly_spend"]]

print(top_customers.to_string(index=False))

# Save plan analysis report
plan_analysis.to_csv(OUTPUT_PATH)

print("\nAnalysis report saved:", OUTPUT_PATH)
print("\nCUSTOMER BEHAVIOUR ANALYSIS COMPLETED!")