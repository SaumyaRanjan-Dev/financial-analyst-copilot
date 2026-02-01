from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from agents.base_agent import BaseAgent
from agents.a2a_protocol import A2AClient, A2AMessage, A2AResponse
import os

app = FastAPI(title="Orchestrator Agent")

# Agent Registry (in production this would be discovery)
AGENT_REGISTRY = {
    "document_agent": os.getenv("DOCUMENT_AGENT_URL", "http://localhost:8081"),
    "market_data_agent": os.getenv("MARKET_DATA_AGENT_URL", "http://localhost:8082"),
    "sentiment_agent": os.getenv("SENTIMENT_AGENT_URL", "http://localhost:8083"),
    "risk_agent": os.getenv("RISK_AGENT_URL", "http://localhost:8084"),
    "report_agent": os.getenv("REPORT_AGENT_URL", "http://localhost:8085"),
}

class TaskRequest(BaseModel):
    sender: str
    task_id: str
    action: str
    payload: Dict[str, Any]
    context: Optional[Dict[str, Any]] = None

class OrchestratorAgent(BaseAgent):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.a2a_client = A2AClient(AGENT_REGISTRY)

    async def decompose_task(self, query: str) -> List[Dict[str, Any]]:
        prompt = f"""
        Decompose the following financial research query into sub-tasks for specialized agents.
        Query: {query}
        
        Available Agents:
        - document_agent: For parsing SEC filings and extracting text.
        - market_data_agent: For stock prices, fundamentals, and financial metrics.
        - sentiment_agent: For news sentiment and earnings call tone.
        - risk_agent: For identifying risk factors and red flags.
        
        Return a JSON list of tasks, each with 'receiver', 'action', and 'payload'.
        Example: [{{"receiver": "market_data_agent", "action": "get_metrics", "payload": {{"ticker": "AAPL", "metrics": ["PE", "EPS"]}}}}]
        """
        response_text = await self.generate(prompt)
        # In a real implementation, we'd parse the JSON from response_text
        import json
        import re
        try:
            # Simple regex to find the JSON array if the model includes thinking/text
            match = re.search(r'\[.*\]', response_text, re.DOTALL)
            if match:
                return json.loads(match.group())
            return []
        except:
            return []

orchestrator = OrchestratorAgent()

@app.post("/a2a/task")
async def handle_task(request: TaskRequest):
    if request.action == "orchestrate":
        query = request.payload.get("query")
        sub_tasks = await orchestrator.decompose_task(query)
        
        results = []
        for task_data in sub_tasks:
            msg = A2AMessage(
                sender="orchestrator",
                receiver=task_data["receiver"],
                task_id=f"{request.task_id}_{task_data['receiver']}",
                action=task_data["action"],
                payload=task_data["payload"],
                context=request.context
            )
            res = await orchestrator.a2a_client.send_task(msg)
            results.append(res)
            
        return {
            "task_id": request.task_id,
            "status": "completed",
            "result": results
        }
    
    return {"task_id": request.task_id, "status": "failed", "error": f"Unknown action: {request.action}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
