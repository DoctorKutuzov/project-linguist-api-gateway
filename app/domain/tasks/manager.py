import asyncio

from app.core.singlton import Singleton


class TaskManager(metaclass=Singleton):
    def __init__(self):
        # TODO: need to replace list to RabbitMQ
        self.__queue = []

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass

    async def add_tasks_to_queue(self, task):
        self.__queue.append(task)

    async def track_tasks(self):
        while True:
            await asyncio.sleep(5)
            if self.__queue:
                self.__queue, success_task = self.__queue[:-1], self.__queue[-1]
                yield success_task
