from app.domain.tasks.manager import LocalTaskManager
from app.domain.tasks.productive import ProductiveTask
from app.domain.tasks.unproductive import UnproductiveTask
from pydantic.alias_generators import to_snake

from app.domain.tasks.queue import QueueTask


class TaskFactory:
    unproductive_tasks: dict[str, QueueTask] = {
        to_snake(task_.__name__): task_
        for task_ in UnproductiveTask.__subclasses__()
    }
    productive_tasks: dict[str, QueueTask] = {
        to_snake(task_.__name__): task_
        for task_ in ProductiveTask.__subclasses__()
    }
    tasks: dict[str, QueueTask] = {**productive_tasks, **unproductive_tasks}

    @staticmethod
    def get(task_name: str) -> type(QueueTask):
        task_: QueueTask | None = TaskFactory.tasks.get(task_name)
        if isinstance(task_, type(QueueTask)):
            return task_

        raise NameError

    @staticmethod
    def get_tasks(is_productive=None) -> list[str]:
        match is_productive:
            case True:
                return list(TaskFactory.productive_tasks.keys())
            case False:
                return list(TaskFactory.unproductive_tasks.keys())
            case _:
                return list(TaskFactory.tasks.keys())


class TaskManagerFactory:
    def __init__(self, task_manager_type: str):
        self.types = {
            'local': LocalTaskManager,
        }
        self.task_manager = self.types[task_manager_type]

    def __call__(self):
        return self.task_manager()
