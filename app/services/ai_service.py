import json
import re
from typing import Dict, Any, List
from app.models.schemas import ExecutionPlan, PlanStep

class AIService:
    async def generate_plan(self, query: str) -> ExecutionPlan:
        """
        Simulates an AI Planner.
        In a real scenario, this would call an LLM with the provided tools.
        """
        query = query.lower()
        steps = []

        # Logic for "Who created post X?" or "Details of post X and author"
        post_match = re.search(r"post (\d+)", query)
        
        if post_match:
            post_id = int(post_match.group(1))
            # Step 1: Get Post
            steps.append(PlanStep(
                step=1,
                action="get_post_by_id",
                params={"post_id": post_id}
            ))

            # Step 2: Get User (using result from Step 1)
            steps.append(PlanStep(
                step=2,
                action="get_user_by_id",
                params={"user_id": "$step1.userId"}
            ))
        
        # If no post mentioned, but user id mentioned (for simple testing)
        else:
            user_match = re.search(r"user (\d+)", query)
            if user_match:
                user_id = int(user_match.group(1))
                steps.append(PlanStep(
                    step=1,
                    action="get_user_by_id",
                    params={"user_id": user_id}
                ))

        return ExecutionPlan(steps=steps)

ai_service = AIService()
