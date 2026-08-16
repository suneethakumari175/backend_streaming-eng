from fastapi import FastAPI
from backend.api import websocket

app = FastAPI(title="VisionEdge Backend")

app.include_router(websocket.router)


@app.get("/")
def home():
    return {"message": "VisionEdge API running"}