"""
Точка входа FastAPI-приложения.
"""
import uvicorn
from fastapi import FastAPI
from app.endpoints import auth, files, ws

app = FastAPI(title="Linguistic Analysis Gateway", version="1.0.0")

# Регистрируем эндпоинты с префиксом v1
app.include_router(auth.router, prefix="/v1/auth", tags=["auth"])
app.include_router(files.router, prefix="/v1/files", tags=["files"])
app.include_router(ws.router, prefix="/v1/ws", tags=["ws"])

@app.get("/")
async def root():
    return {"service": "API Gateway", "version": "v1"}



if __name__ == '__main__':
    uvicorn.run(
        app,
        host='0.0.0.0',
        port=8001
    )