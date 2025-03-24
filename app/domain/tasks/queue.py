from abc import ABC


class QueueTask(ABC):
    is_productive = None

    def __init__(self, **values):
        for value_name, value in values.items():
            setattr(self, value_name, value)
