import uvicorn
from fastapi import FastAPI

from routers import router_storages

app = FastAPI()
app.include_router(router_storages)

if __name__ == '__main__':
    uvicorn.run(
        app,
        host='0.0.0.0',
        port=8074
    )
