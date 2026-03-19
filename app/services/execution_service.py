from typing import Dict, Any, List, Optional
from app.models.schemas import ExecutionPlan, PlanStep, TraceEntry, ExecutionOutput
from app.registry.tools import TOOLS

class ExecutionEngine:
    async def run_plan(self, plan: ExecutionPlan) -> ExecutionOutput:
        results = {}
        trace = []
        
        # 1. Validate plan before execution
        try:
            self._validate_plan(plan)
        except ValueError as e:
            # Plan-level validation error
            return ExecutionOutput(results=results, trace=[])

        # 2. Sequential execution
        for step_data in plan.steps:
            current_trace = TraceEntry(
                step=step_data.step,
                action=step_data.action,
                params=step_data.params,
                status="pending"
            )
            
            try:
                # Resolve variables
                resolved_params = self._resolve_variables(step_data.params, results)
                
                # Execute tool
                tool_func = TOOLS.get(step_data.action)
                if not tool_func:
                    raise ValueError(f"Unknown tool: {step_data.action}")
                
                result = await tool_func(**resolved_params)
                results[f"step{step_data.step}"] = result
                
                current_trace.status = "success"
                trace.append(current_trace)
                
            except Exception as e:
                current_trace.status = "error"
                current_trace.error = str(e)
                trace.append(current_trace)
                
                # Stop further execution on error (POC behavior)
                break
                
        return ExecutionOutput(results=results, trace=trace)

    def _validate_plan(self, plan: ExecutionPlan):
        """Ensures all variable references point to existing steps."""
        step_ids = {s.step for s in plan.steps}
        for step in plan.steps:
            for value in step.params.values():
                if isinstance(value, str) and value.startswith("$"):
                    ref_step = self._parse_step_ref(value)
                    if ref_step not in step_ids:
                        raise ValueError(f"Invalid step reference: {value} (Step {ref_step} not in plan)")

    def _resolve_variables(self, params: Dict[str, Any], results: Dict[str, Any]) -> Dict[str, Any]:
        resolved = {}
        for key, value in params.items():
            if isinstance(value, str) and value.startswith("$"):
                # Use safer split logic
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
        """Helper to extract step ID from a reference like $step1 or $step1.field"""
        try:
            # Remove $ and split by . if present
            content = value[1:]
            step_part = content.split(".")[0]
            # Assumes format "stepX"
            return int(step_part.replace("step", ""))
        except:
            raise ValueError(f"Invalid variable format: {value}")

    def _parse_variable(self, value: str) -> (int, str):
        """Parses $stepX.field into (X, field)"""
        try:
            content = value[1:] # remove $
            step_part, field_key = content.split(".", 1)
            step_id = int(step_part.replace("step", ""))
            return step_id, field_key
        except Exception:
            raise ValueError(f"Invalid variable reference format: {value}")

execution_engine = ExecutionEngine()
