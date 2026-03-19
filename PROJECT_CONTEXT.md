# Project Context: API Orchestration Engine (POC)

## Overview
This project is an AI-powered API orchestration system that converts natural language queries into executable multi-step plans. It acts as a bridge between an AI planner and a deterministic execution engine.

## Core Architectural Principles (STRICT)
1. **AI is ONLY a planner**: It generates a JSON execution plan but does NOT execute it.
2. **Deterministic Execution**: The engine runs the plan steps sequentially and resolves dynamic data dependencies (`$stepX.field`).
3. **Tool Registry**: AI interacts with tools, not directly with APIs.
4. **Loose Coupling**: The orchestration logic is independent of the underlying API implementation.

## Mental Model
- **Plan**: A list of sequential steps with parameters.
- **Variable Resolution**: Powering multi-step reasoning by passing data from previous steps into the current step.
- **Aggregation**: Combining results into a unified human-readable answer.

## Current Status
- Project structure initialized (Python/FastAPI).
- Skills and Workflows defined.
- Core implementation (in progress).
