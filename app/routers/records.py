import json
import os

from fastapi import APIRouter, UploadFile

from app.core import STORAGE_PATH
from app.domain import TaskManager, TaskFactory
from app.routers.schemas import HandleRecordRequest

router_records = APIRouter(
    prefix='/records',
    tags=['records']
)

JOURNAL_PATH = f'{STORAGE_PATH}/journal.json'


@router_records.get('/{username}')
async def show_records(username: str):
    with open(JOURNAL_PATH, 'r') as f:
        journal = json.load(f)
    user_records = journal.get(username, [])
    return {'msg': 'success', 'content': user_records}


@router_records.post('/{username}/upload')
async def upload_record(username: str, record: UploadFile):
    # save file
    try:
        with open(os.path.join(STORAGE_PATH, username, record.filename), 'wb') as f:
            f.write(record.file.read())
    except FileNotFoundError as e:
        print(e)
        os.mkdir(os.path.join(STORAGE_PATH, username))
        with open(os.path.join(STORAGE_PATH, username, record.filename), 'wb') as f:
            f.write(record.file.read())

    # write to journal
    with open(JOURNAL_PATH, 'r') as f:
        journal = json.load(f)
    journal[username] = journal.get(username, [])
    if record.filename not in journal[username]:
        journal[username].append(record.filename)
    with open(JOURNAL_PATH, 'w') as fw:
        json.dump(journal, fw, ensure_ascii=False, indent=4)
    return {'msg': 'success', 'content': f'{record.filename} uploaded'}


@router_records.post('/{record_uuid}/handle')
async def handle_record(record_uuid: str, handle_params: HandleRecordRequest):
    async with TaskManager() as tm:
        for task in handle_params.tasks:
            task_ = TaskFactory.get(task.name.value)(record_uuid=record_uuid, **task.values)
            await tm.add_tasks_to_queue(task_)
    return {'msg': 'success', 'content': 'all the tasks successfully queued'}
