import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "segmented_customers.csv"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Plot style
sns.set_theme(style="whitegrid")

print("CUSTOMER ANALYTICS VISUALIZATION")
print("=" * 45)

# 1. Customer spending distribution
plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="monthly_spend",
    bins=6,
    kde=True
)

plt.title("Customer Monthly Spending Distribution")
plt.xlabel("Monthly Spend")
plt.ylabel("Number of Customers")

plt.savefig(REPORT_DIR / "spending_distribution.png")
plt.close()

# 2. Spending by subscription plan
plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="plan",
    y="monthly_spend",
    errorbar=None
)

plt.title("Average Spending by Plan")
plt.xlabel("Subscription Plan")
plt.ylabel("Average Monthly Spend")

plt.savefig(REPORT_DIR / "spending_by_plan.png")
plt.close()

# 3. Customer segment distribution
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="customer_segment"
)

plt.title("Customer Segment Distribution")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")

plt.savefig(REPORT_DIR / "customer_segments.png")
plt.close()

# 4. Churn distribution
plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="churn"
)

plt.title("Customer Churn Distribution")
plt.xlabel("Churn (0 = Active, 1 = Churned)")
plt.ylabel("Number of Customers")

plt.savefig(REPORT_DIR / "churn_distribution.png")
plt.close()

# 5. Tenure vs Monthly Spending
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="tenure_months",
    y="monthly_spend",
    hue="plan",
    s=100
)

plt.title("Customer Tenure vs Monthly Spending")
plt.xlabel("Tenure (Months)")
plt.ylabel("Monthly Spend")

plt.savefig(REPORT_DIR / "tenure_vs_spending.png")
plt.close()

print("\n5 Visualizations Generated Successfully!")

print("\nSaved Files:")
print("1. spending_distribution.png")
print("2. spending_by_plan.png")
print("3. customer_segments.png")
print("4. churn_distribution.png")
print("5. tenure_vs_spending.png")

print("\nReport Directory:", REPORT_DIR)
print("\nCUSTOMER ANALYTICS VISUALIZATION COMPLETED!")