from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any, Optional
from agents.base_agent import BaseAgent

app = FastAPI(title="Risk Agent")

class TaskRequest(BaseModel):
    sender: str
    task_id: str
    action: str
    payload: Dict[str, Any]
    context: Optional[Dict[str, Any]] = None

class RiskAgent(BaseAgent):
    async def extract_risks(self, ticker: str) -> Dict[str, Any]:
        prompt = f"Identify the top 5 risk factors for {ticker} based on recent filings."
        response = await self.generate(prompt)
        return {"risks": response}

risk_agent = RiskAgent()

@app.post("/a2a/task")
async def handle_task(request: TaskRequest):
    if request.action == "get_risks":
        ticker = request.payload.get("ticker")
        result = await risk_agent.extract_risks(ticker)
        return {
            "task_id": request.task_id,
            "status": "completed",
            "result": result
        }
    
    return {"task_id": request.task_id, "status": "failed", "error": f"Unknown action: {request.action}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8084)
