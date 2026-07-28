def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

def test_register_and_login(client):
    # Register new user
    register_payload = {
        "email": "testuser@taskpulse.io",
        "password": "Password@123",
        "full_name": "Test Engineer",
        "job_title": "QA Automation Engineer"
    }
    reg_res = client.post("/api/v1/auth/register", json=register_payload)
    assert reg_res.status_code == 201
    assert reg_res.json()["success"] is True

    # Login
    login_data = {
        "username": "testuser@taskpulse.io",
        "password": "Password@123"
    }
    login_res = client.post("/api/v1/auth/login", data=login_data)
    assert login_res.status_code == 200
    res_json = login_res.json()
    assert res_json["success"] is True
    assert "access_token" in res_json["data"]
