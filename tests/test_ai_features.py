import sys
from pathlib import Path

import pandas as pd

# Add project root to Python path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.customer_intelligence_assistant import (
    CustomerIntelligenceAssistant
)

from src.ai_customer_insights_generator import (
    AICustomerInsightsGenerator
)

from src.natural_language_customer_query import (
    NaturalLanguageCustomerQuery
)

from src.ai_recommendation_engine import (
    AIRecommendationEngine
)


def test_customer_intelligence_assistant():

    assistant = CustomerIntelligenceAssistant()

    result = assistant.answer("How many customers?")

    assert "10" in result


def test_total_revenue():

    assistant = CustomerIntelligenceAssistant()

    result = assistant.answer("What is the total revenue?")

    assert "18400" in result.replace(",", "")


def test_insights_generator():

    generator = AICustomerInsightsGenerator()

    report = generator.generate_insights()

    assert "CUSTOMER OVERVIEW" in report
    assert "REVENUE INSIGHTS" in report
    assert "BUSINESS RECOMMENDATIONS" in report


def test_churn_risk_insights():

    generator = AICustomerInsightsGenerator()

    report = generator.generate_insights()

    assert "High Risk Customers: 2" in report
    assert "Medium Risk Customers: 1" in report
    assert "Low Risk Customers: 7" in report


def test_natural_language_query():

    assistant = NaturalLanguageCustomerQuery()

    result = assistant.process_query("How many customers?")

    assert "10" in result


def test_active_customers_query():

    assistant = NaturalLanguageCustomerQuery()

    result = assistant.process_query("Show active customers")

    assert "7" in result


def test_high_risk_customer_query():

    assistant = NaturalLanguageCustomerQuery()

    result = assistant.process_query("Show high risk customers")

    assert "Rahul" in result
    assert "Anitha" in result


def test_recommendation_engine():

    engine = AIRecommendationEngine()

    recommendations = engine.generate_all_recommendations()

    assert isinstance(recommendations, pd.DataFrame)
    assert not recommendations.empty

    assert recommendations["customer_id"].nunique() == 10


def test_high_risk_recommendations():

    engine = AIRecommendationEngine()

    recommendations = engine.generate_all_recommendations()

    high_risk = recommendations[
        recommendations["churn_risk"] == "High Risk"
    ]

    assert high_risk["customer_id"].nunique() == 2


def test_recommendation_output_columns():

    engine = AIRecommendationEngine()

    recommendations = engine.generate_all_recommendations()

    expected_columns = [
        "customer_id",
        "name",
        "plan",
        "monthly_spend",
        "churn_risk",
        "recommendation"
    ]

    for column in expected_columns:
        assert column in recommendations.columns