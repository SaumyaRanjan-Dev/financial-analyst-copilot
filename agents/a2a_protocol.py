from dataclasses import dataclass, asdict
from typing import Any, Optional, Dict, List
import httpx
import json
import asyncio

@dataclass
class A2AMessage:
    sender: str
    receiver: str
    task_id: str
    action: str
    payload: Dict[str, Any]
    context: Optional[Dict[str, Any]] = None

@dataclass
class A2AResponse:
    task_id: str
    status: str  # "completed", "failed", "pending"
    result: Any = None
    error: Optional[str] = None

class A2AClient:
    def __init__(self, agent_registry: Dict[str, str]):
        self.registry = agent_registry  # {"agent_name": "endpoint_url"}
        self.client = httpx.AsyncClient(timeout=120.0)
    
    async def send_task(self, message: A2AMessage) -> A2AResponse:
        endpoint = self.registry.get(message.receiver)
        if not endpoint:
            return A2AResponse(
                task_id=message.task_id,
                status="failed",
                error=f"Unknown agent: {message.receiver}"
            )
        
        try:
            response = await self.client.post(
                f"{endpoint}/a2a/task",
                json=asdict(message)
            )
            response.raise_for_status()
            data = response.json()
            return A2AResponse(**data)
        except Exception as e:
            return A2AResponse(
                task_id=message.task_id,
                status="failed",
                error=str(e)
            )
    
    async def broadcast(self, message: A2AMessage, agents: List[str]) -> List[A2AResponse]:
        """Send same task to multiple agents in parallel"""
        tasks = []
        for agent in agents:
            msg = A2AMessage(
                sender=message.sender,
                receiver=agent,
                task_id=f"{message.task_id}_{agent}",
                action=message.action,
                payload=message.payload,
                context=message.context
            )
            tasks.append(self.send_task(msg))
        return await asyncio.gather(*tasks)
    
    async def close(self):
        await self.client.aclose()
