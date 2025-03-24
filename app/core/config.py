import os

STORAGE_PATH: str = os.path.join(os.getcwd(), 'app', 'storages')
DEBUG: bool = os.environ.get('DEBUG') == 'True'