"""
Доменная модель пользователя.
Описывает действия, которые пользователь может совершить.
"""
from app.schemas.user import UserCredentialsSchema, UserResponseSchema
from app.auth import create_access_token

class User:
    """Пользователь системы."""
    def __init__(self, data: UserResponseSchema = None):
        self._data = data

    async def register(self, credentials: UserCredentialsSchema, broker, secret_key: str, algorithm: str) -> str:
        """
        Регистрирует нового пользователя, отправляя команду через брокер.
        Возвращает JWT-токен для нового пользователя.
        """
        # Отправляем запрос на регистрацию в шину (RPC)
        response = await broker.call("user.register", credentials.model_dump())
        user_data = UserResponseSchema.model_validate(response)
        self._data = user_data
        # Генерируем JWT
        token = create_access_token(user_data.id, secret_key, algorithm)
        return token

    async def login(self, credentials: UserCredentialsSchema, broker, secret_key: str, algorithm: str) -> str:
        """
        Аутентифицирует пользователя через брокер.
        Возвращает JWT-токен при успехе.
        """
        response = await broker.call("user.login", credentials.model_dump())
        user_data = UserResponseSchema.model_validate(response)
        self._data = user_data
        token = create_access_token(user_data.id, secret_key, algorithm)
        return token

    @property
    def id(self) -> int:
        return self._data.id if self._data else None

    @property
    def username(self) -> str:
        return self._data.username if self._data else None

    def to_dict(self) -> dict:
        return self._data.model_dump() if self._data else {}

    @classmethod
    def from_dict(cls, raw: dict) -> "User":
        return cls(UserResponseSchema.model_validate(raw))