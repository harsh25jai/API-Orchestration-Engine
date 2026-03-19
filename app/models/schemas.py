from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class ChatRequest(BaseModel):
    message: str

class PlanStep(BaseModel):
    step: int
    action: str
    params: Dict[str, Any]

class ExecutionPlan(BaseModel):
    steps: List[PlanStep]

class ChatResponse(BaseModel):
    answer: str
    data: Dict[str, Any]
    steps: List[str]
