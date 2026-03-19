from pydantic import BaseModel, Field, field_validator
from typing import List, Dict, Any, Optional

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)

class PlanStep(BaseModel):
    step: int = Field(..., gt=0)
    action: str = Field(..., min_length=1)
    params: Dict[str, Any] = Field(default_factory=dict)

class ExecutionPlan(BaseModel):
    steps: List[PlanStep] = Field(..., min_length=1)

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
    answer: str = Field(..., min_length=1)
    data: Dict[str, Any]
    trace: List[TraceEntry]
