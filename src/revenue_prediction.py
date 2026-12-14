import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "segmented_customers.csv"

MODEL_DIR = BASE_DIR / "artifacts"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "revenue_prediction_model.pkl"

# Load dataset
df = pd.read_csv(DATA_PATH)

print("CUSTOMER REVENUE PREDICTION")
print("=" * 40)

# Select features and target
features = ["age", "tenure_months", "total_purchases"]
X = df[features]
y = df["monthly_spend"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42
)

# Create ML pipeline
model = Pipeline([
    ("scaler", StandardScaler()),
    ("regressor", LinearRegression())
])

# Train model
model.fit(X_train, y_train)

print("\nModel Training Completed!")
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

# Predictions
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nMODEL EVALUATION")
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("R2 Score:", round(r2, 2))

print("\nActual vs Predicted Revenue:")
results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": predictions.round(2)
})
print(results)

# Save model
joblib.dump(model, MODEL_PATH)

print("\nRevenue model saved successfully!")
print("Model Path:", MODEL_PATH)

print("\nREVENUE PREDICTION COMPLETED!")