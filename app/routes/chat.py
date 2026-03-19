from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.services.ai_service import ai_service
from app.services.execution_service import execution_engine

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        # Step 1: AI generates plan
        plan = await ai_service.generate_plan(request.message)
        
        if not plan.steps:
            return ChatResponse(
                answer="I couldn't identify any actions to take for your query.",
                data={},
                steps=[]
            )

        # Step 2: Execution Engine runs plan
        results = await execution_engine.run_plan(plan)

        # Step 3: Format Response
        # (Simplified formatting for POC)
        answer = format_answer(request.message, results)
        
        return ChatResponse(
            answer=answer,
            data=results,
            steps=[f"Executed {step.action}" for step in plan.steps]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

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
