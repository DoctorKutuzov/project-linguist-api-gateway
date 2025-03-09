from app.routers.auth import router_auth
from app.routers.storages import router_storages

api = (
    router_auth,
    router_storages,
)
