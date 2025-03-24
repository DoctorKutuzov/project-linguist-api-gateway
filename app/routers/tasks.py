import os

from fastapi import APIRouter, WebSocket
from fastapi.params import Depends
from fastapi.responses import HTMLResponse

from app.core import DEBUG
from app.domain import (
    TaskManagerFactory,
    TaskFactory,
    AbstractTaskManager,
)
from app.routers.schemas.tasks import UnproductiveTaskParamsEnum

router_tasks = APIRouter(
    prefix='/tasks',
    tags=['tasks']
)


@router_tasks.post('/{record_uuid}/{task}')
async def handle_task(record_uuid: str,
                      task: UnproductiveTaskParamsEnum,
                      values: dict[str, dict],
                      task_manager: AbstractTaskManager = Depends(
                          TaskManagerFactory('local' if DEBUG else 'rabbitmq')
                      )):
    task_ = TaskFactory.get(task.value)(record_uuid=record_uuid, **values)
    async with task_manager as tm:
        await tm.add_tasks_to_queue(task_)
    return {'msg': 'success', 'content': f'the {task.value} successfully queued'}


@router_tasks.get('/monitor')
async def show_monitor():
    with open(os.path.join('app', 'core', 'monitor.html'), 'r') as html:
        return HTMLResponse(html.read())


@router_tasks.websocket('/ws')
async def track_tasks(websocket: WebSocket,
                      task_manager: AbstractTaskManager = Depends(
                          TaskManagerFactory('local' if DEBUG else 'rabbitmq')
                      )):
    await websocket.accept()
    async with task_manager as tm:
        async for success_task in tm.track_tasks():
            await websocket.send_text(f'{success_task}')
