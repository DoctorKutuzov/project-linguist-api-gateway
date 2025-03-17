from pydantic import BaseModel

from app.routers.schemas.tasks import ProductiveTaskParams


class HandleRecordRequest(BaseModel):
    tasks: list[ProductiveTaskParams]
