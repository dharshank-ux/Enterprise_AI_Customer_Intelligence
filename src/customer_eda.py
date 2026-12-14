import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_customers.csv"

df = pd.read_csv(DATA_PATH)

print("=" * 45)
print("ENTERPRISE CUSTOMER INTELLIGENCE - EDA")
print("=" * 45)

# 1. Total customers
print("\n1. Total Customers:")
print(df["customer_id"].nunique())

# 2. Average monthly spending
print("\n2. Average Monthly Spend:")
print(df["monthly_spend"].mean())

# 3. Customer churn analysis
print("\n3. Churn Distribution:")
print(df["churn"].value_counts())

# 4. City-wise customers
print("\n4. City-wise Customers:")
print(df["city"].value_counts())

# 5. Plan-wise customers
print("\n5. Plan-wise Customers:")
print(df["plan"].value_counts())

# 6. Average spending by plan
print("\n6. Average Spending by Plan:")
print(df.groupby("plan")["monthly_spend"].mean())

print("\nEDA COMPLETED SUCCESSFULLY!")