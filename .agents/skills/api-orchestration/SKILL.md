---
name: API Orchestration Engine
description: Guidance for building and maintaining the API Orchestration Engine POC.
---

# API Orchestration Engine Skill

This skill provides context and instructions for working with the API Orchestration Engine (POC).

## Core Architecture
The system follows a 5-component modular design:
1. **Tool Registry**: Maps tool names to implementations.
2. **AI Planning Layer**: Generates JSON execution plans.
3. **Execution Engine**: Deterministic, supports variable resolution ($stepX.field).
4. **API Service Layer**: JSONPlaceholder integration.
5. **Chat Endpoint**: The main entry point for user queries.

## Development Principles
- **Minimalism**: Avoid over-engineering.
- **Determinism**: The execution engine must be predictable.
- **JSON-Only Planning**: The AI must only return valid JSON plans.
- **Variable Resolution**: Support `$stepX.field` syntax for data pass-through.

## Common Tasks
- **Adding a Tool**: Register it in `app/registry/tools.py` and ensure the `AIPlanner` knows about it.
- **Testing**: Use the provided sample queries to verify the end-to-end flow.
