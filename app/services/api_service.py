import httpx
from app.utils.config import config

class APIService:
    async def get_post_by_id(self, post_id: int):
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{config.BASE_URL}/posts/{post_id}")
            response.raise_for_status()
            return response.json()

    async def get_user_by_id(self, user_id: int):
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{config.BASE_URL}/users/{user_id}")
            response.raise_for_status()
            return response.json()

api_service = APIService()
