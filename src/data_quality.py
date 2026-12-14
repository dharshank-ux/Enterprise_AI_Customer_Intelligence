import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "customers.csv"

df = pd.read_csv(DATA_PATH)

print("DATA QUALITY REPORT")
print("=" * 40)

# Missing values
print("\n1. Missing Values:")
print(df.isnull().sum())

# Duplicate records
print("\n2. Duplicate Records:")
print(df.duplicated().sum())

# Data types
print("\n3. Data Types:")
print(df.dtypes)

# Statistical summary
print("\n4. Statistical Summary:")
print(df.describe())

# Unique customers
print("\n5. Unique Customer IDs:")
print(df["customer_id"].nunique())

print("\nDATA QUALITY CHECK COMPLETED!")