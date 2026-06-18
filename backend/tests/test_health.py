def test_health_check_returns_ok(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert data["service"] == "network-monitoring-backend"
    assert "timestamp" in data
