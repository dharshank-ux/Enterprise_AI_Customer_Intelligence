from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)


def test_health_api():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_home_api():
    response = client.get("/api")

    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_customers_api():
    response = client.get("/customers")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) == 10
    assert data[0]["customer_id"] == "C001"


def test_recommendations_api():
    response = client.get("/recommendations")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0
    assert "recommendation" in data[0]


def test_insights_api():
    response = client.get("/insights")

    assert response.status_code == 200
    assert "insights" in response.json()


def test_dashboard_page():
    response = client.get("/")

    assert response.status_code == 200
    assert "Enterprise AI Customer Intelligence" in response.text