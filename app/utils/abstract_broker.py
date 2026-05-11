"""
Абстрактный класс для брокера сообщений.
"""
from abc import ABC, abstractmethod
from typing import Any

class AbstractBroker(ABC):
    """Интерфейс взаимодействия с очередью сообщений."""
    @abstractmethod
    async def call(self, routing_key: str, message: dict) -> dict:
        """Удалённый вызов процедуры (RPC)."""
        pass

    @abstractmethod
    async def publish(self, routing_key: str, message: dict) -> None:
        """Публикация события."""
        pass