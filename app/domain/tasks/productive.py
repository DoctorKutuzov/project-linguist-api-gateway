from app.domain.tasks.queue import QueueTask


class ProductiveTask(QueueTask):
    is_productive = True
    pass


class DividingTextSyntagmasTask(ProductiveTask):
    pass


class MakingRecordIntonationMarkersTask(ProductiveTask):
    pass


class TranscribingRecordTask(ProductiveTask):
    pass


class DeterminingRecordFrequenciesTask(ProductiveTask):
    pass


class DeterminingRecordIntonationContourTask(ProductiveTask):
    pass
