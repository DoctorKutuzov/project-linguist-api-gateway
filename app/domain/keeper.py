from abc import ABC, abstractmethod
from uuid import uuid4


class AbstractKeeper(ABC):
    def __init__(self):
        pass

    @property
    @abstractmethod
    def __data_uuid(self) -> str:
        return str(uuid4())

    @abstractmethod
    async def store(self, data: bytes, owner=None, **kwargs) -> str | None:
        pass

    @abstractmethod
    async def extract(self, data_uuid: str, owner=None, **kwargs) -> bytes | None:
        pass


class LocalKeeper(AbstractKeeper):
    def __init__(self):
        super().__init__()

    @property
    def __data_uuid(self) -> str:
        return super().__data_uuid

    async def store(self, data: bytes, owner=None, **kwargs) -> str | None:
        pass

    async def extract(self, data_uuid: str, owner=None, **kwargs) -> bytes | None:
        pass
