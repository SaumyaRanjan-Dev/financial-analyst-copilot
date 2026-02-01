from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any, Optional, List
from agents.base_agent import BaseAgent
import yfinance as yf

app = FastAPI(title="Market Data Agent")

class TaskRequest(BaseModel):
    sender: str
    task_id: str
    action: str
    payload: Dict[str, Any]
    context: Optional[Dict[str, Any]] = None

class MarketDataAgent(BaseAgent):
    async def get_metrics(self, ticker: str, metrics: List[str]) -> Dict[str, Any]:
        stock = yf.Ticker(ticker)
        info = stock.info
        return {m: info.get(m) for m in metrics if m in info}

market_agent = MarketDataAgent()

@app.post("/a2a/task")
async def handle_task(request: TaskRequest):
    if request.action == "get_metrics":
        ticker = request.payload.get("ticker")
        metrics = request.payload.get("metrics", ["trailingPE", "forwardPE", "marketCap"])
        data = await market_agent.get_metrics(ticker, metrics)
        return {
            "task_id": request.task_id,
            "status": "completed",
            "result": data
        }
    
    return {"task_id": request.task_id, "status": "failed", "error": f"Unknown action: {request.action}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8082)
