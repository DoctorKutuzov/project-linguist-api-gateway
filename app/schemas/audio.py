"""
Pydantic-схемы для аудиофайлов и их результатов.
"""
from pydantic import BaseModel
from datetime import datetime

class AudioFileMetadataSchema(BaseModel):
    file_id: str
    filename: str
    uploaded_by: int
    uploaded_at: datetime
    status: str  # pending, processing, done, error

class AudioFileUploadResponseSchema(BaseModel):
    file_id: str
    message: str = "File uploaded successfully"