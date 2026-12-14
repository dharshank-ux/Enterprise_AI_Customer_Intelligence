# Enterprise AI Customer Intelligence

## Project Overview

Enterprise AI Customer Intelligence is a Python-based customer analytics project designed to analyze customer behavior, predict churn risk, perform customer segmentation, estimate revenue, and generate personalized customer recommendations.

The project includes a FastAPI backend and a web-based dashboard for displaying customer insights.

## Key Features

- Customer Data Ingestion and Cleaning
- Exploratory Data Analysis
- Customer Churn Prediction
- Customer Segmentation using K-Means
- Revenue Prediction
- Customer Behavior Analysis
- Customer Lifetime Value Estimation
- Churn Risk Analysis
- AI-Based Customer Insights
- Natural Language Customer Queries
- Customer Recommendation Engine
- FastAPI Backend
- Interactive Web Dashboard
- API Testing using Pytest

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- FastAPI
- Uvicorn
- HTML
- CSS
- JavaScript
- Pytest

## Project Structure

text
Enterprise_AI_Customer_Intelligence/
│
├── artifacts/
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
├── frontend/
│   └── index.html
│
├── logs/
├── notebooks/
├── reports/
├── src/
│   ├── api.py
│   ├── churn_prediction.py
│   ├── customer_segmentation.py
│   ├── revenue_prediction.py
│   ├── customer_intelligence_assistant.py
│   ├── ai_customer_insights_generator.py
│   ├── natural_language_customer_query.py
│   └── ai_recommendation_engine.py
│
├── tests/
│   ├── test_ai_features.py
│   └── test_api.py
│
└── README.md


## Installation

Activate the project virtual environment.

Install the required packages:

bash
python -m pip install pandas numpy scikit-learn matplotlib fastapi uvicorn pytest httpx


## Run the Application

Start the FastAPI server:

bash
python -m uvicorn src.api:app --reload


Open the dashboard:

text
http://127.0.0.1:8000/


## API Endpoints

| Endpoint | Description |
|---|---|
| GET /api | API home |
| GET /health | Health check |
| GET /customers | Customer information |
| GET /insights | Customer insights report |
| GET /recommendations | Customer recommendations |

API documentation:

text
http://127.0.0.1:8000/docs


## Run Tests

Run the API tests:

bash
python -m pytest tests/test_api.py -v


Run all project tests:

bash
python -m pytest -v


## Dashboard

The dashboard displays:

- Total Customers
- Active Customers
- Churned Customers
- Monthly Revenue
- High Risk Customers
- Churn Rate
- Customer Details
- Customer Recommendations

## Project Outcome

This project demonstrates how customer data analytics and machine learning can support customer retention, business intelligence, revenue analysis, and personalized recommendations.

## Note

This project uses a small synthetic customer dataset for learning and demonstration purposes. Model evaluation results should not be treated as production performance.

---

Developed as an Enterprise AI Customer Intelligence project.