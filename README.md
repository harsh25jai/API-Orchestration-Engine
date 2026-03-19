# AI Orchestration Engine (POC)

A senior-architected backend system for AI-powered API orchestration.

## Features
- **AI Planning**: Converts natural language to JSON execution plans.
- **Deterministic Execution**: Sequential step execution with robust error handling.
- **Variable Resolution**: Support for `$stepX.field` references for dynamic data flow.
- **FastAPI Backend**: High-performance asynchronous API.
- **Dockerized**: Ready for containerized deployment.

## Project Structure
```text
/app
  main.py            # Entry point
  /routes
    chat.py          # Chat endpoint logic
  /services
    ai_service.py    # AI Planner
    execution_service.py # Deterministic Engine
    api_service.py   # JSONPlaceholder client
  /registry
    tools.py         # Tool definitions
  /models
    schemas.py       # Pydantic models
/requirements.txt    # Dependencies
/Dockerfile          # Container config
/docker-compose.yml  # Orchestration
```

## Setup & Running

### 1. Local Setup (venv)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m app.main
```

### 2. Docker Setup
```bash
docker-compose up --build
```

## API Usage

### User Query
`POST /chat`
```json
{
  "message": "Who created post 1?"
}
```

### Response
```json
{
  "answer": "The post 'sunt aut facere...' was created by Leanne Graham.",
  "data": {
    "step1": { ... },
    "step2": { ... }
  },
  "trace": [
    {
      "step": 1,
      "action": "get_post_by_id",
      "params": { "post_id": 1 },
      "status": "success"
    },
    {
      "step": 2,
      "action": "get_user_by_id",
      "params": { "user_id": 1 },
      "status": "success"
    }
  ]
}
```

## Sample Queries
- "Who created post 1?"
- "Details of post 2 and author"
- "Show info for user 5"

## Design Principles
1. **AI as a Planner**: No direct execution by AI.
2. **Deterministic Execution**: Predictable, sequential engine.
3. **Execution Trace**: Detailed logs for transparency and debugging.
4. **Variable Resolution**: Safe, validated data pass-through.
