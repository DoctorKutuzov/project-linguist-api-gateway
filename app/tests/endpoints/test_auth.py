"""
Тесты для эндпоинтов аутентификации.
"""
def test_register(client):
    response = client.post("/v1/auth/register", json={"username": "testuser", "password": "testpass"})
    assert response.status_code == 201
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login(client):
    response = client.post("/v1/auth/login", json={"username": "testuser", "password": "testpass"})
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data