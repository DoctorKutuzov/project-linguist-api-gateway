from abc import ABC, abstractmethod
import os
from uuid import uuid4

from app.core import STORAGE_PATH


class AbstractKeeper(ABC):
    def __init__(self):
        pass

    @property
    def _data_uuid(self) -> str:
        return str(uuid4())

    @abstractmethod
    def store(
            self,
            data: bytes,
            file_extension: str,
            owner=None,
            dirs_chain=tuple()
    ) -> str | None:
        pass

    @abstractmethod
    def extract(self,
                record_uuid: str,
                owner: str | None = None,
                dirs_chain: tuple[str, ...] = tuple()) -> bytes | None:
        pass


class LocalKeeper(AbstractKeeper):
    def __init__(self):
        super().__init__()

    @staticmethod
    def __store(data: bytes, target_path: str):
        with open(target_path, 'wb') as f:
            f.write(data)

    @staticmethod
    def __extract(target_path: str):
        with open(target_path, 'rb') as f:
            return f.read()

    def store(
            self,
            data: bytes,
            file_extension: str,
            owner: str | None = None,
            dirs_chain: tuple[str, ...] = tuple()
    ) -> str:
        full_chain: tuple[str, ...] = tuple(filter(bool, (STORAGE_PATH, owner, *dirs_chain)))
        target_path = os.path.join(*full_chain, f'{self._data_uuid}.{file_extension}')
        try:
            self.__store(data, target_path)
        except FileNotFoundError as e:
            print(e)
            os.mkdir(os.path.join(*full_chain))
            self.__store(data, target_path)
        return target_path

    def extract(self,
                record_uuid: str,
                owner: str | None = None,
                dirs_chain: tuple[str, ...] = tuple()) -> bytes | None:
        full_chain: tuple[str, ...] = tuple(filter(bool, (STORAGE_PATH, owner, *dirs_chain)))
        for root, dirs, files in os.walk(os.path.join(*full_chain)):
            for file in files:
                if file.startswith(record_uuid):
                    return self.__extract(os.path.join(*full_chain, file))
        print(f'No such record-file {record_uuid}')


class KeeperFactory:
    def __init__(self, keeper_type: str):
        self.types = {
            'local': LocalKeeper,
        }
        self.keeper = self.types[keeper_type]

    def __call__(self):
        return self.keeper()
