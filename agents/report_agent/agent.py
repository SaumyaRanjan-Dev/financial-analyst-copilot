from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any, Optional
from agents.base_agent import BaseAgent

app = FastAPI(title="Report Agent")

class TaskRequest(BaseModel):
    sender: str
    task_id: str
    action: str
    payload: Dict[str, Any]
    context: Optional[Dict[str, Any]] = None

class ReportAgent(BaseAgent):
    async def generate_thesis(self, ticker: str, data: Dict[str, Any]) -> str:
        prompt = f"Generate a comprehensive investment thesis for {ticker} using the following data: {data}"
        return await self.generate(prompt)

report_agent = ReportAgent()

@app.post("/a2a/task")
async def handle_task(request: TaskRequest):
    if request.action == "generate_thesis":
        ticker = request.payload.get("ticker")
        data = request.payload.get("data", {})
        thesis = await report_agent.generate_thesis(ticker, data)
        return {
            "task_id": request.task_id,
            "status": "completed",
            "result": thesis
        }
    
    return {"task_id": request.task_id, "status": "failed", "error": f"Unknown action: {request.action}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8085)
