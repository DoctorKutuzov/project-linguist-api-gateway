"""
Заглушка S3-хранилища для DEBUG-режима. Хранит файлы в оперативной памяти.
"""
from app.utils.abstract_storage import AbstractStorage

class DebugStorage(AbstractStorage):
    """Хранилище в виде словаря."""
    def __init__(self):
        self._store = {}

    async def put(self, key: str, data: bytes) -> None:
        self._store[key] = data

    async def get(self, key: str) -> bytes:
        return self._store.get(key, b"")