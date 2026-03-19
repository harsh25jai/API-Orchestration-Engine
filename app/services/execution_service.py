import logging
import httpx
from typing import Dict, Any, List, Optional
from app.models.schemas import ExecutionPlan, PlanStep, TraceEntry, ExecutionOutput
from app.registry.tools import TOOLS

logger = logging.getLogger(__name__)

class ExecutionEngine:
    async def run_plan(self, plan: ExecutionPlan) -> ExecutionOutput:
        results = {}
        trace = []
        
        try:
            self._validate_plan(plan)
        except ValueError as e:
            logger.error(f"Plan validation failed: {e}")
            return ExecutionOutput(results=results, trace=[])

        for step_data in plan.steps:
            current_trace = TraceEntry(
                step=step_data.step,
                action=step_data.action,
                params=step_data.params,
                status="pending"
            )
            
            try:
                resolved_params = self._resolve_variables(step_data.params, results)
                
                tool_func = TOOLS.get(step_data.action)
                if not tool_func:
                    raise ValueError(f"Unknown tool: {step_data.action}")
                
                result = await tool_func(**resolved_params)
                results[f"step{step_data.step}"] = result
                current_trace.status = "success"
                trace.append(current_trace)
                
            except (httpx.HTTPStatusError, httpx.RequestError, ValueError) as e:
                # Handle expected errors
                logger.warning(f"Step {step_data.step} failed: {e}")
                current_trace.status = "error"
                current_trace.error = str(e)
                trace.append(current_trace)
                break
            except Exception as e:
                # Re-raise unexpected errors with full traceback
                logger.exception(f"Unexpected error in Step {step_data.step}: {e}")
                current_trace.status = "error"
                current_trace.error = "Internal execution error"
                trace.append(current_trace)
                raise
                
        return ExecutionOutput(results=results, trace=trace)

    def _validate_plan(self, plan: ExecutionPlan):
        step_ids = {s.step for s in plan.steps}
        for step in plan.steps:
            for value in step.params.values():
                if isinstance(value, str) and value.startswith("$"):
                    ref_step = self._parse_step_ref(value)
                    if ref_step not in step_ids:
                        raise ValueError(f"Invalid step reference: {value}")

    def _resolve_variables(self, params: Dict[str, Any], results: Dict[str, Any]) -> Dict[str, Any]:
        resolved = {}
        for key, value in params.items():
            if isinstance(value, str) and value.startswith("$"):
                step_id, field_key = self._parse_variable(value)
                step_key = f"step{step_id}"
                
                if step_key not in results:
                    raise ValueError(f"Result for step {step_id} not available")
                
                step_result = results[step_key]
                if field_key not in step_result:
                    raise ValueError(f"Field '{field_key}' missing in step {step_id} output")
                
                resolved[key] = step_result[field_key]
            else:
                resolved[key] = value
        return resolved

    def _parse_step_ref(self, value: str) -> int:
        try:
            content = value[1:]
            parts = content.split(".")
            step_part = parts[0]
            return int(step_part.replace("step", ""))
        except:
            raise ValueError(f"Invalid variable format: {value}")

    def _parse_variable(self, value: str) -> (int, str):
        if not value.startswith("$") or "." not in value:
             raise ValueError(f"Malformed placeholder: {value}")
        
        try:
            content = value[1:]
            parts = content.split(".", 1)
            if len(parts) < 2:
                raise ValueError(f"Malformed placeholder (missing field): {value}")
                
            step_part, field_key = parts
            step_id = int(step_part.replace("step", ""))
            return step_id, field_key
        except Exception:
            raise ValueError(f"Invalid variable reference format: {value}")

execution_engine = ExecutionEngine()
