from typing import Dict, Any, List
from app.models.schemas import ExecutionPlan, PlanStep
from app.registry.tools import TOOLS

class ExecutionEngine:
    async def run_plan(self, plan: ExecutionPlan) -> Dict[str, Any]:
        results = {}
        
        for step_data in plan.steps:
            resolved_params = self._resolve_variables(step_data.params, results)
            
            tool_func = TOOLS.get(step_data.action)
            if not tool_func:
                raise ValueError(f"Unknown tool: {step_data.action}")
            
            try:
                result = await tool_func(**resolved_params)
                results[f"step{step_data.step}"] = result
            except Exception as e:
                results[f"step{step_data.step}"] = {"error": str(e)}
                # Short circuit on error for POC simplicity
                break
                
        return results

    def _resolve_variables(self, params: Dict[str, Any], results: Dict[str, Any]) -> Dict[str, Any]:
        resolved = {}
        for key, value in params.items():
            if isinstance(value, str) and value.startswith("$"):
                # Format: $stepX.field
                parts = value[1:].split(".")
                step_key = parts[0]
                field_key = parts[1]
                
                if step_key not in results:
                    raise ValueError(f"Step reference not found: {step_key}")
                
                step_result = results[step_key]
                if field_key not in step_result:
                    raise ValueError(f"Field '{field_key}' not found in {step_key} output")
                
                resolved[key] = step_result[field_key]
            else:
                resolved[key] = value
        return resolved

execution_engine = ExecutionEngine()
