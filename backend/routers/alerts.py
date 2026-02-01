from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_alerts():
    return [{"id": "1", "ticker": "AAPL", "message": "New 8-K filing detected"}]
