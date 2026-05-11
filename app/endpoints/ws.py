"""
WebSocket-эндпоинт для получения уведомлений о завершении обработки.
"""
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, Query
from app.auth import verify_token
from app.config import get_settings, Settings
from typing import Optional

router = APIRouter()

@router.websocket("/")
async def websocket_notifications(
    websocket: WebSocket,
    token: Optional[str] = Query(None),
    settings: Settings = Depends(get_settings)
):
    """
    WebSocket-соединение. Ожидается передача JWT-токена в параметре 'token'.
    После аутентификации клиент получает уведомления о результатах обработки его файлов.
    """
    await websocket.accept()
    # Проверка токена
    if not token:
        await websocket.close(code=1008, reason="Token missing")
        return
    try:
        user_id = verify_token(token, settings.JWT_SECRET_KEY, settings.JWT_ALGORITHM)
    except Exception:
        await websocket.close(code=1008, reason="Invalid token")
        return

    # В DEBUG-режиме имитируем отправку тестового уведомления каждые 5 секунд
    if settings.DEBUG:
        import asyncio
        try:
            while True:
                await websocket.send_json({"type": "task_completed", "file_id": "debug-test", "status": "done"})
                await asyncio.sleep(5)
        except WebSocketDisconnect:
            pass
    else:
        # TODO: подписаться на очередь RabbitMQ для сообщений, предназначенных user_id
        # и пересылать их через websocket
        await websocket.send_json({"message": "Real-time notifications not implemented yet"})
        await websocket.close()