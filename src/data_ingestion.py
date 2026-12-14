import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "customers.csv"

# Load customer dataset
df = pd.read_csv(DATA_PATH)

print("CUSTOMER DATA LOADED SUCCESSFULLY!")
print("-" * 40)

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
print(df.info())