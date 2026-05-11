"""
Доменная модель аудиофайла.
Описывает действия, связанные с загрузкой, запросом обработки и получением результата.
"""
from typing import Optional
from fastapi import UploadFile
from app.schemas.audio import AudioFileMetadataSchema, AudioFileUploadResponseSchema
from datetime import datetime

class AudioFile:
    """Аудиофайл, загружаемый в систему."""
    def __init__(self, metadata: AudioFileMetadataSchema = None):
        self._metadata = metadata

    async def upload(self, file: UploadFile, user_id: int, storage, broker) -> "AudioFile":
        """
        Загружает файл в хранилище S3 и отправляет событие о новом файле.
        Возвращает объект AudioFile с заполненными метаданными.
        """
        contents = await file.read()
        file_key = f"uploads/{user_id}/{file.filename}"
        await storage.put(file_key, contents)

        # Формируем метаданные
        now = datetime.utcnow()
        metadata = AudioFileMetadataSchema(
            file_id=file_key,
            filename=file.filename,
            uploaded_by=user_id,
            uploaded_at=now,
            status="pending"
        )
        self._metadata = metadata

        # Публикуем событие
        await broker.publish("file.uploaded", {
            "file_id": file_key,
            "user_id": user_id,
            "filename": file.filename
        })
        return self

    def request_processing(self, broker) -> None:
        """
        Отправляет запрос на обработку файла.
        """
        if self._metadata:
            broker.publish("file.process", {"file_id": self._metadata.file_id})

    async def get_result(self, broker) -> Optional[bytes]:
        """
        Запрашивает результат обработки (PDF) через брокер и возвращает байты.
        """
        if not self._metadata:
            return None
        response = await broker.call("file.get_result", {"file_id": self._metadata.file_id})
        pdf_key = response.get("pdf_key")
        if not pdf_key:
            return None
        return await broker.get_storage().get(pdf_key)

    @property
    def file_id(self) -> str:
        return self._metadata.file_id if self._metadata else None

    @property
    def status(self) -> str:
        return self._metadata.status if self._metadata else None

    def to_dict(self) -> dict:
        return self._metadata.model_dump() if self._metadata else {}

    @classmethod
    def from_dict(cls, raw: dict) -> "AudioFile":
        return cls(AudioFileMetadataSchema.model_validate(raw))