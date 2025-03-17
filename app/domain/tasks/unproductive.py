from app.domain.tasks.queue import QueueTask


class UnproductiveTask(QueueTask):
    is_productive = False
    pass


class ReadingTextSyntagmasTask(UnproductiveTask):
    pass


class ViewingRecordIntonationMarkersTask(UnproductiveTask):
    pass


class ReadingTextTranscriptTask(UnproductiveTask):
    pass


class ReadingTextFrequenciesTask(UnproductiveTask):
    pass


class ViewingRecordIntonationContourTask(UnproductiveTask):
    pass
