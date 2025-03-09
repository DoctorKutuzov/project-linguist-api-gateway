import json
import hashlib
import os

from fastapi import APIRouter, HTTPException

router_auth = APIRouter(
    prefix='/auth',
    tags=['authentication']
)

USERS_PATH = os.path.join(os.getcwd(), 'app', 'users.json')


@router_auth.post('/login')
async def login(username: str, password: str):
    with open(USERS_PATH, 'r') as fr:
        users = json.load(fr)
    current_user = users.get(username, {})
    if current_user and current_user.get('password') == hashlib.sha256(password.encode()).hexdigest():
        users[username]['is_login'] = True
        with open(USERS_PATH, 'w') as fw:
            json.dump(users, fw, ensure_ascii=False, indent=4)
        return {'msg': 'success', 'content': username}
    raise HTTPException(status_code=401, detail='These username or password are not correct')


@router_auth.post('/logout')
async def logout(username: str, password: str):
    with open(USERS_PATH, 'r') as fr:
        users = json.load(fr)
    current_user = users.get(username, {})
    if current_user and current_user.get('password') == hashlib.sha256(password.encode()).hexdigest():
        users[username]['is_login'] = False
        with open(USERS_PATH, 'w') as fw:
            json.dump(users, fw, ensure_ascii=False, indent=4)
        return {'msg': 'success', 'content': username}
    raise HTTPException(status_code=401, detail='These username or password are not correct')
