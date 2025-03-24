import asyncio
from abc import abstractmethod

from app.core.singlton import Singleton


class AbstractTaskManager(metaclass=Singleton):
    def __init__(self):
        pass

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass

    @abstractmethod
    async def add_tasks_to_queue(self, task):
        pass

    @abstractmethod
    async def track_tasks(self):
        pass


class LocalTaskManager(AbstractTaskManager):
    def __init__(self):
        super().__init__()
        self.__queue = []

    async def add_tasks_to_queue(self, task):
        self.__queue.append(task)

    async def track_tasks(self):
        while True:
            await asyncio.sleep(5)
            if self.__queue:
                self.__queue, success_task = self.__queue[:-1], self.__queue[-1]
                yield success_task
