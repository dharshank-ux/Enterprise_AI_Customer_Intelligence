import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "segmented_customers.csv"
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = REPORT_DIR / "customer_lifetime_value.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

print("CUSTOMER LIFETIME VALUE ANALYSIS")
print("=" * 45)

# Estimate customer lifetime value
# Assumption: current monthly spend continues for an estimated 12 months
df["estimated_clv"] = df["monthly_spend"] * 12

# Display customer CLV
print("\n1. CUSTOMER LIFETIME VALUE")
print(
    df[["customer_id", "name", "monthly_spend", "estimated_clv"]]
    .sort_values("estimated_clv", ascending=False)
    .to_string(index=False)
)

# CLV by subscription plan
print("\n2. CLV BY PLAN")

plan_clv = df.groupby("plan").agg(
    customer_count=("customer_id", "count"),
    average_clv=("estimated_clv", "mean"),
    total_clv=("estimated_clv", "sum")
).round(2)

print(plan_clv)

# CLV by customer segment
print("\n3. CLV BY CUSTOMER SEGMENT")

segment_clv = df.groupby("customer_segment").agg(
    customer_count=("customer_id", "count"),
    average_clv=("estimated_clv", "mean"),
    total_clv=("estimated_clv", "sum")
).round(2)

print(segment_clv)

# Overall CLV statistics
print("\n4. OVERALL CLV STATISTICS")
print("Average CLV:", round(df["estimated_clv"].mean(), 2))
print("Total Estimated CLV:", round(df["estimated_clv"].sum(), 2))
print("Highest CLV:", round(df["estimated_clv"].max(), 2))

# Save report
df.to_csv(OUTPUT_PATH, index=False)

print("\nCLV report saved:", OUTPUT_PATH)
print("\nCUSTOMER LIFETIME VALUE ANALYSIS COMPLETED!")