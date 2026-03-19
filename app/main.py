from fastapi import FastAPI
from app.routes import chat
from app.services.api_service import api_service

app = FastAPI(title="AI Orchestration Engine POC")

@app.on_event("shutdown")
async def shutdown_event():
    await api_service.close()

app.include_router(chat.router)

@app.get("/")
async def root():
    return {"message": "AI Orchestration Engine is running."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
