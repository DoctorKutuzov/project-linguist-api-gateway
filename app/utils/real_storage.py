"""
Реальная реализация хранилища на основе aioboto3 (S3/MinIO).
"""
import aioboto3
from app.utils.abstract_storage import AbstractStorage
from app.config import Settings

class RealStorage(AbstractStorage):
    def __init__(self, settings: Settings):
        self._settings = settings
        self._session = aioboto3.Session()

    async def put(self, key: str, data: bytes) -> None:
        async with self._session.client(
            's3',
            endpoint_url=self._settings.S3_ENDPOINT,
            aws_access_key_id=self._settings.S3_ACCESS_KEY,
            aws_secret_access_key=self._settings.S3_SECRET_KEY,
            region_name=self._settings.S3_REGION
        ) as s3:
            await s3.put_object(Bucket=self._settings.S3_BUCKET_NAME, Key=key, Body=data)

    async def get(self, key: str) -> bytes:
        async with self._session.client(
            's3',
            endpoint_url=self._settings.S3_ENDPOINT,
            aws_access_key_id=self._settings.S3_ACCESS_KEY,
            aws_secret_access_key=self._settings.S3_SECRET_KEY,
            region_name=self._settings.S3_REGION
        ) as s3:
            response = await s3.get_object(Bucket=self._settings.S3_BUCKET_NAME, Key=key)
            return await response['Body'].read()