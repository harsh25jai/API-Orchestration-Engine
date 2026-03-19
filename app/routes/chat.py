import logging
from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.services.ai_service import ai_service
from app.services.execution_service import execution_engine

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        # Step 1: AI generates plan
        plan = await ai_service.generate_plan(request.message)
        
        if not plan.steps:
            return ChatResponse(
                answer="I couldn't identify any actions to take for your query.",
                data={},
                trace=[]
            )

        # Step 2: Execution Engine runs plan (Enhanced)
        execute_output = await execution_engine.run_plan(plan)

        # Step 3: Format Response
        answer = format_answer(request.message, execute_output.results)
        
        return ChatResponse(
            answer=answer,
            data=execute_output.results,
            trace=execute_output.trace
        )
    except Exception as e:
        if isinstance(e, HTTPException):
            raise
        logger.exception("Internal server error during chat processing")
        raise HTTPException(status_code=500, detail="Internal server error") from e

def format_answer(query: str, results: dict) -> str:
    """Simple response formatting logic."""
    if "step1" in results and "step2" in results:
        post_title = results["step1"].get("title", "Unknown")
        user_name = results["step2"].get("name", "Unknown")
        return f"The post '{post_title}' was created by {user_name}."
    elif "step1" in results:
        # For simple queries
        if "name" in results["step1"]:
            return f"User info: {results['step1'].get('name')}"
        return f"Post info: {results['step1'].get('title')}"
    return "I processed your request but couldn't format a specific answer."
