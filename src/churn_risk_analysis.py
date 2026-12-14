import pandas as pd
import joblib

from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "segmented_customers.csv"
MODEL_PATH = BASE_DIR / "artifacts" / "churn_model.pkl"

REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = REPORT_DIR / "churn_risk_analysis.csv"

# Load dataset and trained model
df = pd.read_csv(DATA_PATH)
model = joblib.load(MODEL_PATH)

print("CUSTOMER CHURN RISK ANALYSIS")
print("=" * 45)

# Select model features
features = [
    "age",
    "monthly_spend",
    "tenure_months",
    "total_purchases"
]

X = df[features]

# Predict churn probability
churn_probabilities = model.predict_proba(X)[:, 1]

df["churn_probability"] = churn_probabilities

# Assign risk levels
def assign_risk(probability):
    if probability >= 0.70:
        return "High Risk"
    elif probability >= 0.40:
        return "Medium Risk"
    else:
        return "Low Risk"

df["churn_risk"] = df["churn_probability"].apply(assign_risk)

# Display customer risk
print("\n1. CUSTOMER-WISE CHURN RISK")

print(
    df[
        [
            "customer_id",
            "name",
            "monthly_spend",
            "churn_probability",
            "churn_risk"
        ]
    ].to_string(index=False)
)

# Risk distribution
print("\n2. CHURN RISK DISTRIBUTION")

print(df["churn_risk"].value_counts())

# Risk summary
print("\n3. CHURN RISK SUMMARY")

risk_summary = df.groupby("churn_risk").agg(
    customer_count=("customer_id", "count"),
    average_monthly_spend=("monthly_spend", "mean")
).round(2)

print(risk_summary)

# Save report
df.to_csv(OUTPUT_PATH, index=False)

print("\nChurn risk report saved:", OUTPUT_PATH)
print("\nCHURN RISK ANALYSIS COMPLETED!")