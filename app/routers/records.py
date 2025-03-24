import json
from io import BytesIO

from fastapi import APIRouter, UploadFile

from fastapi.params import Depends
from fastapi.responses import StreamingResponse

from app.core import STORAGE_PATH, DEBUG
from app.domain import (
    AbstractKeeper,
    AbstractTaskManager,
    KeeperFactory,
    TaskManagerFactory,
    TaskFactory,
)
from app.routers.schemas import HandleRecordRequest

router_records = APIRouter(
    prefix='/records',
    tags=['records']
)

JOURNAL_PATH = f'{STORAGE_PATH}/journal.json'


@router_records.get('/{username}')
async def show_records(username: str):
    # TODO: список файлов нужно брать из кролика через таски!!!
    with open(JOURNAL_PATH, 'r') as f:
        journal = json.load(f)
    user_records = journal.get(username, [])
    return {'msg': 'success', 'content': user_records}


@router_records.post('/{username}/upload')
async def upload_record(username: str,
                        record: UploadFile,
                        keeper: AbstractKeeper = Depends(KeeperFactory('local' if DEBUG else 'minio'))):
    record_path = keeper.store(
        data=record.file.read(),
        file_extension=record.filename.rpartition('.')[-1],
        owner=username
    )
    return {'msg': 'success', 'content': record_path}


@router_records.get('/{username}/download/{record_uuid}', response_class=StreamingResponse)
async def download_record(username: str,
                          record_uuid: str,
                          keeper: AbstractKeeper = Depends(KeeperFactory('local' if DEBUG else 'minio'))):
    # TODO: расширение файла и общцю инфу из него нужно брать из кролика через таски!!!
    file_extension = 'wav'
    record = keeper.extract(record_uuid=record_uuid, owner=username)
    content_type = media_type = 'audio/mpeg' if file_extension == 'mp3' else 'audio/wav'
    return StreamingResponse(BytesIO(record), headers={'content-type': content_type}, media_type=media_type)


@router_records.post('/{record_uuid}/handle')
async def handle_record(record_uuid: str,
                        handle_params: HandleRecordRequest,
                        task_manager: AbstractTaskManager = Depends(
                            TaskManagerFactory('local' if DEBUG else 'rabbitmq')
                        )):
    async with task_manager as tm:
        for task in handle_params.tasks:
            task_ = TaskFactory.get(task.name.value)(record_uuid=record_uuid, **task.values)
            await tm.add_tasks_to_queue(task_)
    return {'msg': 'success', 'content': 'all the tasks successfully queued'}
