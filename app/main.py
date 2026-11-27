from fastapi import FastAPI
from app.routers import chat

app = FastAPI(title="AI Learning backend")

app.include_router(chat.router) 

@app.get("/health") 
def health_check():
    return {"status": "ok"}