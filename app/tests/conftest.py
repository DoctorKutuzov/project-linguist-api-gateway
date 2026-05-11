"""
Фикстуры для тестов.
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.config import get_settings, Settings

@pytest.fixture
def client():
    """Тестовый клиент FastAPI."""
    return TestClient(app)

@pytest.fixture
def debug_settings():
    """Задаёт DEBUG-режим для тестов."""
    return Settings(
        DEBUG=True,
        S3_ENDPOINT="",
        S3_ACCESS_KEY="",
        S3_SECRET_KEY="",
        S3_BUCKET_NAME="test",
        S3_REGION="",
        RABBITMQ_HOST="",
        RABBITMQ_PORT=5672,
        RABBITMQ_USER="",
        RABBITMQ_PASS="",
        RABBITMQ_VHOST="",
        JWT_SECRET_KEY="testsecret",
        JWT_ALGORITHM="HS256"
    )

@pytest.fixture
def auth_token(client):
    """Получает JWT-токен через эндпоинт регистрации."""
    response = client.post("/v1/auth/register", json={"username": "testuser", "password": "testpass"})
    assert response.status_code == 201
    return response.json()["access_token"]