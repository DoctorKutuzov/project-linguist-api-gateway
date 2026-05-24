"""
Эндпоинты для работы с аудиофайлами.
"""
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, status
from starlette.responses import Response

from app.domain.audio_file import AudioFile
from app.dependencies import get_broker, get_storage
from app.utils.abstract_broker import AbstractBroker
from app.utils.abstract_storage import AbstractStorage
from app.auth import verify_token
from app.config import get_settings, Settings
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

router = APIRouter()
security = HTTPBearer()


@router.post("/upload", status_code=status.HTTP_201_CREATED)
async def upload_file(
        file: UploadFile = File(...),
        credentials: HTTPAuthorizationCredentials = Depends(security),
        broker: AbstractBroker = Depends(get_broker),
        storage: AbstractStorage = Depends(get_storage),
        settings: Settings = Depends(get_settings)
):
    """
    Загрузка аудиофайла. Требуется JWT-токен.
    """
    user_id = verify_token(credentials.credentials, settings.JWT_SECRET_KEY, settings.JWT_ALGORITHM)
    audio = AudioFile()
    try:
        await audio.upload(file, user_id, storage, broker)
        return {"file_id": audio.file_id, "message": "File uploaded successfully"}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/{file_id}/download")
async def download_result(
        file_id: str,
        # В реальном приложении потребуется проверить права доступа
        broker: AbstractBroker = Depends(get_broker),
        storage: AbstractStorage = Depends(get_storage)
):
    """
    Получение PDF-результата обработки по идентификатору файла.
    """
    # Создаём временный объект AudioFile с известным file_id
    metadata = {"file_id": file_id, "filename": "", "uploaded_by": 0, "uploaded_at": None, "status": "done"}
    # Валидируем через схему (для простоты)
    from app.schemas.audio import AudioFileMetadataSchema
    audio = AudioFile(AudioFileMetadataSchema.model_validate(metadata))
    try:
        pdf_bytes = await audio.get_result(broker)
        if pdf_bytes is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Result not ready")
        return Response(content=pdf_bytes, media_type="application/pdf")
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
