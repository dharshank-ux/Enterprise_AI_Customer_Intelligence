from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles


# Initialize FastAPI
app = FastAPI(
    title="Enterprise AI Customer Intelligence",
    description="Customer Analytics, Churn Prediction and Recommendations API",
    version="1.0.0"
)


# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "processed"
REPORTS_DIR = BASE_DIR / "reports"
FRONTEND_DIR = BASE_DIR / "frontend"


# -------------------------------
# HOME API
# -------------------------------

@app.get("/api")
def home():
    return {
        "message": "Enterprise AI Customer Intelligence API",
        "status": "success"
    }


# -------------------------------
# HEALTH API
# -------------------------------

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "message": "API is running successfully"
    }


# -------------------------------
# CUSTOMERS API
# -------------------------------

@app.get("/customers")
def get_customers():

    file_path = DATA_DIR / "enriched_customers.csv"

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Customer data not found"
        )

    df = pd.read_csv(file_path)

    return df.fillna("").to_dict(orient="records")


# -------------------------------
# INSIGHTS API
# -------------------------------

@app.get("/insights")
def get_insights():

    file_path = REPORTS_DIR / "ai_customer_insights.txt"

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Insights report not found"
        )

    report = file_path.read_text(encoding="utf-8")

    return {
        "insights": report
    }


# -------------------------------
# RECOMMENDATIONS API
# -------------------------------

@app.get("/recommendations")
def get_recommendations():

    file_path = REPORTS_DIR / "customer_recommendations.csv"

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Recommendations not found"
        )

    df = pd.read_csv(file_path)

    return df.fillna("").to_dict(orient="records")


# -------------------------------
# FRONTEND DASHBOARD
# -------------------------------

if not FRONTEND_DIR.exists():
    raise RuntimeError("Frontend directory not found")

app.mount(
    "/",
    StaticFiles(
        directory=str(FRONTEND_DIR),
        html=True
    ),
    name="frontend"
)