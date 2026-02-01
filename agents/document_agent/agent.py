from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any, Optional
from agents.base_agent import BaseAgent
import os

app = FastAPI(title="Document Agent")

class TaskRequest(BaseModel):
    sender: str
    task_id: str
    action: str
    payload: Dict[str, Any]
    context: Optional[Dict[str, Any]] = None

class DocumentAgent(BaseAgent):
    async def parse_filing(self, ticker: str, filing_type: str) -> str:
        # Simplified implementation using Gemini's multimodal capabilities
        # In production, this would use Document AI or MCP SEC server
        prompt = f"Find and summarize the key points of the latest {filing_type} for {ticker}."
        return await self.generate(prompt)

doc_agent = DocumentAgent()

@app.post("/a2a/task")
async def handle_task(request: TaskRequest):
    if request.action == "analyze_filing":
        ticker = request.payload.get("ticker")
        filing_type = request.payload.get("filing_type", "10-K")
        summary = await doc_agent.parse_filing(ticker, filing_type)
        return {
            "task_id": request.task_id,
            "status": "completed",
            "result": summary
        }
    
    return {"task_id": request.task_id, "status": "failed", "error": f"Unknown action: {request.action}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)
