from fastapi import APIRouter

router = APIRouter()

@router.post("/analyze/{ticker}")
async def analyze_ticker(ticker: str):
    return {"ticker": ticker, "status": "In progress", "tasks": ["Fetching SEC filings", "Analyzing sentiment"]}
