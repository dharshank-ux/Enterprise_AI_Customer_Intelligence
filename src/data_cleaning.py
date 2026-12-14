import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_DIR / "data" / "raw" / "customers.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "cleaned_customers.csv"

# Load dataset
df = pd.read_csv(RAW_PATH)

# Remove duplicate records
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# Clean text columns
text_columns = ["name", "gender", "city", "plan"]

for col in text_columns:
    df[col] = df[col].str.strip()

# Validate customer IDs
df = df.drop_duplicates(subset=["customer_id"])

# Save cleaned dataset
df.to_csv(OUTPUT_PATH, index=False)

print("DATA CLEANING COMPLETED!")
print("Original Records:", pd.read_csv(RAW_PATH).shape[0])
print("Cleaned Records:", df.shape[0])
print("Saved Location:", OUTPUT_PATH)