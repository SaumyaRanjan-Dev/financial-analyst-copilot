from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any, Optional
from agents.base_agent import BaseAgent

app = FastAPI(title="Sentiment Agent")

class TaskRequest(BaseModel):
    sender: str
    task_id: str
    action: str
    payload: Dict[str, Any]
    context: Optional[Dict[str, Any]] = None

class SentimentAgent(BaseAgent):
    async def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        prompt = f"Analyze the sentiment of the following financial text and provide a score from -1 to 1: {text}"
        response = await self.generate(prompt)
        # Simplified parsing
        return {"sentiment_score": 0.5, "analysis": response}

sentiment_agent = SentimentAgent()

@app.post("/a2a/task")
async def handle_task(request: TaskRequest):
    if request.action == "analyze_news":
        news_text = request.payload.get("text", "")
        result = await sentiment_agent.analyze_sentiment(news_text)
        return {
            "task_id": request.task_id,
            "status": "completed",
            "result": result
        }
    
    return {"task_id": request.task_id, "status": "failed", "error": f"Unknown action: {request.action}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8083)
