from abc import ABC
from pydantic.alias_generators import to_snake

# TODO: maybe need tasks-logic
class QueueTask(ABC):
    def __init__(self, **values):
        for value_name, value in values.items():
            setattr(self, value_name, value)


class DividingTextSyntagmasTask(QueueTask):
    pass


class MakingRecordIntonationMarkersTask(QueueTask):
    pass


class TranscribingRecordTask(QueueTask):
    pass


class DeterminingRecordFrequenciesTask(QueueTask):
    pass


class DeterminingRecordIntonationContourTask(QueueTask):
    pass


class TaskFactory:
    tasks: dict[str, QueueTask] = {
        to_snake(task_.__name__): task_
        for task_ in QueueTask.__subclasses__()
    }

    @staticmethod
    def get(task_name: str) -> type(QueueTask):
        task_: QueueTask | None = TaskFactory.tasks.get(task_name)
        if isinstance(task_, type(QueueTask)):
            return task_

        raise NameError

    @staticmethod
    def get_tasks() -> list[str]:
        return list(TaskFactory.tasks.keys())
