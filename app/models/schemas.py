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

class TraceEntry(BaseModel):
    step: int
    action: str
    params: Dict[str, Any]
    status: str
    error: Optional[str] = None

class ExecutionOutput(BaseModel):
    results: Dict[str, Any]
    trace: List[TraceEntry]

class ChatResponse(BaseModel):
    answer: str
    data: Dict[str, Any]
    trace: List[TraceEntry]
