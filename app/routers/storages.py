import json
import os

from fastapi import APIRouter, UploadFile

from app.core import STORAGE_PATH

router_storages = APIRouter(
    prefix='/storages',
    tags=['storages']
)

JOURNAL_PATH = f'{STORAGE_PATH}/journal.json'


@router_storages.get('/{username}/records')
async def show_records(username: str):
    with open(JOURNAL_PATH, 'r') as f:
        journal = json.load(f)
    user_records = journal.get(username, [])
    return {'msg': 'success', 'content': user_records}


@router_storages.post('/{username}/records/upload')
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
