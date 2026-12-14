import pandas as pd
import joblib

from pathlib import Path
from sklearn.metrics import accuracy_score, mean_absolute_error, r2_score

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "segmented_customers.csv"
ARTIFACT_DIR = BASE_DIR / "artifacts"

CHURN_MODEL_PATH = ARTIFACT_DIR / "churn_model.pkl"
SEGMENT_MODEL_PATH = ARTIFACT_DIR / "customer_segmentation_model.pkl"
REVENUE_MODEL_PATH = ARTIFACT_DIR / "revenue_prediction_model.pkl"

print("MODEL EVALUATION AND COMPARISON")
print("=" * 45)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Load saved models
churn_model = joblib.load(CHURN_MODEL_PATH)
segment_model = joblib.load(SEGMENT_MODEL_PATH)
revenue_model = joblib.load(REVENUE_MODEL_PATH)

# Features
churn_features = [
    "age", "monthly_spend", "tenure_months", "total_purchases"
]

revenue_features = [
    "age", "tenure_months", "total_purchases"
]

# Churn model evaluation
X_churn = df[churn_features]
y_churn = df["churn"]

churn_predictions = churn_model.predict(X_churn)
churn_accuracy = accuracy_score(y_churn, churn_predictions)

# Segmentation model evaluation
X_segment = df[revenue_features].copy()
X_segment["monthly_spend"] = df["monthly_spend"]
X_segment = X_segment[
    ["age", "monthly_spend", "tenure_months", "total_purchases"]
]

segment_predictions = segment_model.predict(X_segment)
segment_match = (
    segment_predictions == df["customer_segment"]
).mean() * 100

# Revenue model evaluation
X_revenue = df[revenue_features]
y_revenue = df["monthly_spend"]

revenue_predictions = revenue_model.predict(X_revenue)
revenue_mae = mean_absolute_error(y_revenue, revenue_predictions)
revenue_r2 = r2_score(y_revenue, revenue_predictions)

# Display comparison
results = pd.DataFrame({
    "Model": [
        "Churn Prediction",
        "Customer Segmentation",
        "Revenue Prediction"
    ],
    "Evaluation Metric": [
        "Accuracy (training data)",
        "Cluster Assignment Match",
        "MAE (training data)"
    ],
    "Score": [
        round(churn_accuracy * 100, 2),
        round(segment_match, 2),
        round(revenue_mae, 2)
    ]
})

print("\nMODEL COMPARISON")
print(results.to_string(index=False))

print("\nRevenue Model R2 Score (training data):", round(revenue_r2, 2))

# Save evaluation report
REPORT_PATH = BASE_DIR / "reports" / "model_evaluation.csv"
REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

results.to_csv(REPORT_PATH, index=False)

print("\nEvaluation report saved:", REPORT_PATH)
print("\nMODEL EVALUATION COMPLETED!")