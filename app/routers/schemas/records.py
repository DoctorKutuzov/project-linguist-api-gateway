from pydantic import BaseModel


class TaskParams(BaseModel):
    name: str
    values: dict[str, dict]


class HandleRecordRequest(BaseModel):
    tasks: list[TaskParams]
