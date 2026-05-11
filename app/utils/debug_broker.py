"""
Заглушка брокера для DEBUG-режима. Имитирует успешные ответы.
"""
from app.utils.abstract_broker import AbstractBroker

class DebugBroker(AbstractBroker):
    """Брокер, возвращающий предопределённые ответы и логирующий события."""
    async def call(self, routing_key: str, message: dict) -> dict:
        # Возвращаем фиктивные данные в зависимости от routing_key
        if routing_key == "user.register":
            return {"id": 1, "username": message["username"]}
        elif routing_key == "user.login":
            return {"id": 1, "username": "testuser"}
        elif routing_key == "file.get_result":
            return {"pdf_key": "results/test.pdf"}
        else:
            return {"status": "ok"}

    async def publish(self, routing_key: str, message: dict) -> None:
        # Просто логируем в консоль (для отладки)
        print(f"[DEBUG BROKER] Published to '{routing_key}': {message}")