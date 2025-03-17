from enum import Enum

from pydantic import (
    BaseModel,
    Field,
)

from app.domain import TaskFactory

ProductiveTaskParamsEnum = Enum(
    'ProductiveTaskParamsEnum',
    {t: t for t in TaskFactory.get_tasks(is_productive=True)}
)

UnproductiveTaskParamsEnum = Enum(
    'UnproductiveTaskParamsEnum',
    {t: t for t in TaskFactory.get_tasks(is_productive=False)}
)


class ProductiveTaskParams(BaseModel):
    name: ProductiveTaskParamsEnum = Field(examples=TaskFactory.get_tasks(is_productive=True))
    values: dict[str, dict]
