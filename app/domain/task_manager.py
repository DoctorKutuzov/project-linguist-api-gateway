class TaskManager:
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
        # TODO: need to make logic
        pass
        # async for task in self.__queue.items():
        #     return task
