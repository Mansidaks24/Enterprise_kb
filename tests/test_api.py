from fastapi.testclient import TestClient

from app.api.main import app


client = TestClient(app)


# =====================================================
# ROOT API
# =====================================================

def test_root():

    response = client.get("/")

    assert response.status_code == 200

    assert (
        response.json()["message"]
        == "Enterprise Knowledge Base API Running"
    )


# =====================================================
# HEALTH CHECK
# =====================================================

def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert (
        response.json()["status"]
        == "healthy"
    )


# =====================================================
# QUERY API
# =====================================================

def test_query():

    response = client.post(
        "/query",

        json={
            "query": "average salary"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "final_response" in data

    assert "workflow" in data

    assert "metrics" in data