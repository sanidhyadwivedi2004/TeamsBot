def get_auth_token(client):
    register_payload = {
        "email": "tasktester@taskpulse.io",
        "password": "Password@123",
        "full_name": "Task Tester"
    }
    client.post("/api/v1/auth/register", json=register_payload)
    login_res = client.post("/api/v1/auth/login", data={"username": "tasktester@taskpulse.io", "password": "Password@123"})
    return login_res.json()["data"]["access_token"]

def test_task_crud_lifecycle(client):
    token = get_auth_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    # Create task
    task_data = {
        "title": "Build Automated Test Suite",
        "description": "Cover all endpoints with pytest",
        "priority": "HIGH",
        "estimated_hours": 8.0
    }
    create_res = client.post("/api/v1/tasks", json=task_data, headers=headers)
    assert create_res.status_code == 201
    task_id = create_res.json()["data"]["id"]

    # Filter tasks
    list_res = client.get("/api/v1/tasks", headers=headers)
    assert list_res.status_code == 200
    assert list_res.json()["data"]["total"] >= 1

    # Update task
    update_res = client.put(f"/api/v1/tasks/{task_id}", json={"status": "IN_PROGRESS"}, headers=headers)
    assert update_res.status_code == 200
    assert update_res.json()["data"]["status"] == "IN_PROGRESS"

    # Delete task (Soft delete)
    del_res = client.delete(f"/api/v1/tasks/{task_id}", headers=headers)
    assert del_res.status_code == 200
