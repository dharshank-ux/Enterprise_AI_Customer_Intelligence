import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "enriched_customers.csv"

df = pd.read_csv(DATA_PATH)

print("=" * 45)
print("ENTERPRISE CUSTOMER INTELLIGENCE")
print("DAY 1 FINAL VALIDATION")
print("=" * 45)

print("\n1. Total Records:", len(df))

print("\n2. Total Columns:", len(df.columns))

print("\n3. Column Names:")
print(df.columns.tolist())

print("\n4. Missing Values:")
print(df.isnull().sum())

print("\n5. Duplicate Records:", df.duplicated().sum())

print("\n6. Sample Enriched Data:")
print(df.head())

print("\n7. Final Dataset Status:")

if len(df) == 10 and df["customer_id"].nunique() == 10:
    print("DAY 1 DATA VALIDATION SUCCESSFUL!")
else:
    print("DATA VALIDATION NEEDS REVIEW!")

print("\nFINAL VALIDATION COMPLETED!")