
from fastapi import APIRouter
import httpx

router=APIRouter(prefix="/external",tags=["external"])

@router.get("/get_weather")
async def get_weather():
    async with httpx.AsyncClient(timeout=5) as client:
        response=await client.get("https://api.weatherapi.com/v1/current.json")
    return response.json()

