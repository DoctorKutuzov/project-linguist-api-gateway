from pydantic import BaseModel, Field, field_validator

from app.domain import TaskFactory


class TaskParams(BaseModel):
    name: str = Field(examples=TaskFactory.get_tasks())
    values: dict[str, dict]

    @field_validator('name', mode='before')
    @classmethod
    def approve(cls, task_name):
        if task_name in TaskFactory.get_tasks():
            return task_name


class HandleRecordRequest(BaseModel):
    tasks: list[TaskParams]
