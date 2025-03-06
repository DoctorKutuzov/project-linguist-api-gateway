from fastapi import APIRouter, UploadFile

router_storages = APIRouter(
    prefix='/storages',
    tags=['storages']
)


@router_storages.post('/upload')
async def upload_record(record: UploadFile):
    with open(record.filename, 'wb') as f:
        f.write(record.file.read())
    return {'msg': 'success', 'content': f'{record.filename} uploaded'}
