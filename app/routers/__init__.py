from app.routers.auth import router_auth
from app.routers.records import router_records

api = (
    router_auth,
    router_records,
)
