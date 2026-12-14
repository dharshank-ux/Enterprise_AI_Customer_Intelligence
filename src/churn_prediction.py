import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
from sklearn.pipeline import Pipeline

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "enriched_customers.csv"

MODEL_DIR = BASE_DIR / "artifacts"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "churn_model.pkl"

# Load dataset
df = pd.read_csv(DATA_PATH)

print("CUSTOMER CHURN PREDICTION")
print("=" * 40)

# Select features
features = [
    "age",
    "monthly_spend",
    "tenure_months",
    "total_purchases"
]

X = df[features]
y = df["churn"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y
)

# Create ML pipeline
model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(random_state=42))
])

# Train model
model.fit(X_train, y_train)

print("\nModel Training Completed!")
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

# Predictions
predictions = model.predict(X_test)

# Evaluation
accuracy = accuracy_score(y_test, predictions)

print("\nAccuracy:", round(accuracy * 100, 2), "%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

# Save trained model
joblib.dump(model, MODEL_PATH)

print("\nChurn model saved successfully!")
print("Model Path:", MODEL_PATH)

print("\nCHURN MODEL COMPLETED!")