def register_and_login(client):
    client.post("/api/auth/register", json={"full_name":"Test User","email":"test@example.com","password":"password123"})
    response = client.post("/api/auth/login", json={"email":"test@example.com","password":"password123"})
    return {"Authorization": "Bearer " + response.json()["access_token"]}

def test_register_login(client):
    response = client.post("/api/auth/register", json={"full_name":"Test User","email":"test@example.com","password":"password123"})
    assert response.status_code == 201
    login = client.post("/api/auth/login", json={"email":"test@example.com","password":"password123"})
    assert login.status_code == 200
    assert "access_token" in login.json()

def test_create_lead_and_dashboard(client):
    headers = register_and_login(client)
    response = client.post("/api/leads", headers=headers, json={
        "company":"Acme Ltd","contact_name":"Asha Patil","email":"asha@acme.test",
        "source":"Referral","status":"qualified","deal_value":125000
    })
    assert response.status_code == 201
    summary = client.get("/api/dashboard/summary", headers=headers)
    assert summary.status_code == 200
    assert summary.json()["total_leads"] == 1
    assert summary.json()["pipeline_value"] == 125000.0

def test_leads_require_auth(client):
    assert client.get("/api/leads").status_code == 401
