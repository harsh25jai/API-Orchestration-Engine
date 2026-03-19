import httpx
from app.utils.config import config

class APIService:
    def __init__(self):
        self._client = httpx.AsyncClient(base_url=config.BASE_URL)

    async def get_post_by_id(self, post_id: int):
        response = await self._client.get(f"/posts/{post_id}")
        response.raise_for_status()
        return response.json()

    async def get_user_by_id(self, user_id: int):
        response = await self._client.get(f"/users/{user_id}")
        response.raise_for_status()
        return response.json()

    async def close(self):
        await self._client.aclose()

api_service = APIService()
