"""
Зависимости FastAPI для получения клиентов брокера и хранилища.
"""
from fastapi import Depends
from app.config import get_settings, Settings
from app.utils.abstract_broker import AbstractBroker
from app.utils.abstract_storage import AbstractStorage
from app.utils.debug_broker import DebugBroker
from app.utils.debug_storage import DebugStorage
from app.utils.real_broker import RealBroker
from app.utils.real_storage import RealStorage

# Храним глобальные экземпляры для простоты (в реальном приложении лучше управлять через lifespan)
_broker = None
_storage = None

def get_broker(settings: Settings = Depends(get_settings)) -> AbstractBroker:
    global _broker
    if _broker is None:
        if settings.DEBUG:
            _broker = DebugBroker()
        else:
            _broker = RealBroker(settings)
    return _broker

def get_storage(settings: Settings = Depends(get_settings)) -> AbstractStorage:
    global _storage
    if _storage is None:
        if settings.DEBUG: # for test in docker set False in this row
            _storage = DebugStorage()
        else:
            _storage = RealStorage(settings)
    return _storage