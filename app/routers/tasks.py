from fastapi import APIRouter
from app.domain import TaskManager, TaskFactory
from app.routers.schemas.tasks import UnproductiveTaskParamsEnum

router_tasks = APIRouter(
    prefix='/tasks',
    tags=['tasks']
)


@router_tasks.post('/{record_uuid}/{task}')
async def handle_task(record_uuid: str, task: UnproductiveTaskParamsEnum, values: dict[str, dict]):
    task_ = TaskFactory.get(task.value)(record_uuid=record_uuid, **values)
    async with TaskManager() as tm:
        await tm.add_tasks_to_queue(task_)
    return {'msg': 'success', 'content': f'the {task.value} successfully queued'}
