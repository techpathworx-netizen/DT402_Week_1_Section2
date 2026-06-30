"""Integration tests for the Flask app."""


def test_index_returns_dashboard(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"London Outreach dashboard" in response.data


def test_temperatures_endpoint_returns_json(client):
    response = client.get("/api/temperatures")
    assert response.status_code == 200
    assert response.is_json
    assert len(response.json) > 0


def test_filter_rejects_malformed_month(client):
    response = client.post("/filter", data={"month": "not-a-month"})
    assert response.status_code == 400
