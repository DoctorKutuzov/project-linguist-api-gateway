"""
Эндпоинты регистрации и аутентификации.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.user import UserCredentialsSchema
from app.domain.user import User
from app.dependencies import get_broker
from app.utils.abstract_broker import AbstractBroker
from app.config import get_settings, Settings

router = APIRouter()

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(
    credentials: UserCredentialsSchema,
    broker: AbstractBroker = Depends(get_broker),
    settings: Settings = Depends(get_settings)
):
    """
    Регистрация нового пользователя. Возвращает JWT-токен.
    """
    user = User()
    try:
        token = await user.register(credentials, broker, settings.JWT_SECRET_KEY, settings.JWT_ALGORITHM)
        return {"access_token": token, "token_type": "bearer"}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.post("/login")
async def login(
    credentials: UserCredentialsSchema,
    broker: AbstractBroker = Depends(get_broker),
    settings: Settings = Depends(get_settings)
):
    """
    Аутентификация пользователя. Возвращает JWT-токен.
    """
    user = User()
    try:
        token = await user.login(credentials, broker, settings.JWT_SECRET_KEY, settings.JWT_ALGORITHM)
        return {"access_token": token, "token_type": "bearer"}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")