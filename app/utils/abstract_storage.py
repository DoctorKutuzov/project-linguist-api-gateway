"""
Абстрактный класс для объектного хранилища.
"""
from abc import ABC, abstractmethod

class AbstractStorage(ABC):
    """Интерфейс файлового хранилища."""
    @abstractmethod
    async def put(self, key: str, data: bytes) -> None:
        """Сохраняет объект."""
        pass

    @abstractmethod
    async def get(self, key: str) -> bytes:
        """Возвращает содержимое объекта."""
        pass