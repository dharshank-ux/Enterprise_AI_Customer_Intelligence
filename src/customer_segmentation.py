import pandas as pd
import joblib

from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.pipeline import Pipeline

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "enriched_customers.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "segmented_customers.csv"

MODEL_DIR = BASE_DIR / "artifacts"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "customer_segmentation_model.pkl"

# Load dataset
df = pd.read_csv(DATA_PATH)

print("CUSTOMER SEGMENTATION - KMEANS")
print("=" * 40)

# Select features
features = [
    "age",
    "monthly_spend",
    "tenure_months",
    "total_purchases"
]

X = df[features]

# Create ML pipeline
model = Pipeline([
    ("scaler", StandardScaler()),
    ("kmeans", KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    ))
])

# Train and assign clusters
df["customer_segment"] = model.fit_predict(X)

# Save segmented dataset
df.to_csv(OUTPUT_PATH, index=False)

# Save trained model
joblib.dump(model, MODEL_PATH)

# Display results
print("\nSegmentation Completed!")

print("\nCustomer Segment Distribution:")
print(df["customer_segment"].value_counts().sort_index())

print("\nAverage Spending by Segment:")
print(df.groupby("customer_segment")["monthly_spend"].mean())

print("\nCustomer Segment Details:")
print(df[["customer_id", "name", "monthly_spend", "customer_segment"]])

print("\nDataset Saved:", OUTPUT_PATH)
print("Model Saved:", MODEL_PATH)

print("\nCUSTOMER SEGMENTATION COMPLETED!")