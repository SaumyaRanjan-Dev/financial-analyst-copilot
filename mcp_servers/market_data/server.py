from mcp.server import Server
import yfinance as yf
from typing import List, Dict, Any

app = Server("market-data-mcp")

@app.tool()
async def get_stock_price(ticker: str) -> Dict[str, Any]:
    """Get current stock price and basic info."""
    stock = yf.Ticker(ticker)
    history = stock.history(period="1d")
    if not history.empty:
        return {
            "ticker": ticker,
            "price": history["Close"].iloc[-1],
            "open": history["Open"].iloc[-1],
            "high": history["High"].iloc[-1],
            "low": history["Low"].iloc[-1],
            "volume": history["Volume"].iloc[-1]
        }
    return {"error": "No data found"}

if __name__ == "__main__":
    import asyncio
    asyncio.run(app.run())
