from app.routers.auth import router_auth
from app.routers.records import router_records
from app.routers.tasks import router_tasks

api = (
    router_auth,
    router_records,
    router_tasks,
)
