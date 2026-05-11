"""
Загрузка конфигурации из переменных окружения.
"""
import os
from pydantic import BaseModel

class Settings(BaseModel):
    DEBUG: bool = False
    # S3
    S3_ENDPOINT: str
    S3_ACCESS_KEY: str
    S3_SECRET_KEY: str
    S3_BUCKET_NAME: str = "audiofiles"
    S3_REGION: str = "us-east-1"
    # RabbitMQ
    RABBITMQ_HOST: str = "localhost"
    RABBITMQ_PORT: int = 5672
    RABBITMQ_USER: str = "guest"
    RABBITMQ_PASS: str = "guest"
    RABBITMQ_VHOST: str = "/"
    # JWT
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"

def get_settings() -> Settings:
    """Возвращает объект настроек, заполненный из переменных окружения."""
    return Settings(
        DEBUG=os.getenv("DEBUG", "False").lower() == "true",
        S3_ENDPOINT=os.getenv("S3_ENDPOINT", "http://localhost:9000"),
        S3_ACCESS_KEY=os.getenv("S3_ACCESS_KEY", "minioadmin"),
        S3_SECRET_KEY=os.getenv("S3_SECRET_KEY", "minioadmin"),
        S3_BUCKET_NAME=os.getenv("S3_BUCKET_NAME", "audiofiles"),
        S3_REGION=os.getenv("S3_REGION", "us-east-1"),
        RABBITMQ_HOST=os.getenv("RABBITMQ_HOST", "localhost"),
        RABBITMQ_PORT=int(os.getenv("RABBITMQ_PORT", "5672")),
        RABBITMQ_USER=os.getenv("RABBITMQ_USER", "guest"),
        RABBITMQ_PASS=os.getenv("RABBITMQ_PASS", "guest"),
        RABBITMQ_VHOST=os.getenv("RABBITMQ_VHOST", "/"),
        JWT_SECRET_KEY=os.getenv("JWT_SECRET_KEY", "supersecretdevkey"),
        JWT_ALGORITHM=os.getenv("JWT_ALGORITHM", "HS256")
    )