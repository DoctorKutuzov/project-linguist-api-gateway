"""
Утилиты аутентификации: создание и проверка JWT-токенов.
"""
from datetime import datetime, timedelta
from jose import jwt, JWTError
from fastapi import HTTPException, status
from pydantic import BaseModel

class TokenPayload(BaseModel):
    sub: str  # user_id
    exp: datetime

def create_access_token(user_id: int, secret_key: str, algorithm: str, expires_delta: timedelta = None) -> str:
    """Создаёт JWT-токен с указанным user_id."""
    to_encode = {"sub": str(user_id)}
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(hours=1)
    to_encode["exp"] = expire
    encoded_jwt = jwt.encode(to_encode, secret_key, algorithm=algorithm)
    return encoded_jwt

def verify_token(token: str, secret_key: str, algorithm: str) -> int:
    """Проверяет токен и возвращает user_id. При ошибке выбрасывает HTTPException."""
    try:
        payload = jwt.decode(token, secret_key, algorithms=[algorithm])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        return int(user_id)
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials")