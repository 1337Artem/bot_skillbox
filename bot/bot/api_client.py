import httpx
from .config import BOT_API_URL, BOT_TOKEN

HEADERS = {"X-Bot-Token": BOT_TOKEN} if BOT_TOKEN else {}


async def register_user(telegram_id: str, username: str | None = None, password: str | None = None):
    payload = {"telegram_id": telegram_id, "username": username}
    if password:
        payload["password"] = password
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{BOT_API_URL}/api/users/register",
            json=payload,
            headers=HEADERS,
        )
        resp.raise_for_status()
        return resp.json()


async def login_user(telegram_id: str, password: str):
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{BOT_API_URL}/api/users/login",
            params={"telegram_id": telegram_id, "password": password},
            headers=HEADERS,
        )
        resp.raise_for_status()
        return resp.json()


async def get_my_habits(token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{BOT_API_URL}/api/habits/me",
            headers=headers,
        )
        resp.raise_for_status()
        return resp.json()


async def create_habit(token: str, name: str, description: str | None = None, target_days: int = 21):
    headers = {"Authorization": f"Bearer {token}"}
    # user_id пока заглушка, реально нужно знать id пользователя
    payload = {"name": name, "description": description, "target_days": target_days, "user_id": 1}
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{BOT_API_URL}/api/habits/",
            json=payload,
            headers=headers,
        )
        resp.raise_for_status()
        return resp.json()