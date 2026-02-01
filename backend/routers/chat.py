from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/")
async def chat(request: ChatRequest):
    # This would call the Orchestrator agent
    return {"response": f"Analyzing: {request.message}", "agent_status": "Orchestrator active"}
