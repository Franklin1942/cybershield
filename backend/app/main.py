import asyncio
import os
from collections import deque
from typing import Deque, Dict, List

from dotenv import load_dotenv
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from .services.data_simulator import DataSimulator

load_dotenv()

STREAM_INTERVAL_SECONDS = float(os.getenv("STREAM_INTERVAL_SECONDS", "2"))
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")

app = FastAPI(title="Cyber Shield AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL, "http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

simulator = DataSimulator()
recent_logs: Deque[Dict] = deque(maxlen=200)


@app.get("/")
def root() -> Dict[str, str]:
    return {"name": "Cyber Shield AI API", "docs": "/docs", "websocket": "/ws"}


@app.get("/api/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.get("/api/logs")
def get_logs(limit: int = 50) -> List[Dict]:
    return list(recent_logs)[:limit]


@app.get("/api/stats")
def get_stats() -> Dict[str, int]:
    stats = {"high_risk": 0, "medium_risk": 0, "low_risk": 0, "total": len(recent_logs)}
    for log in recent_logs:
        stats[f"{log['risk_level'].lower()}_risk"] += 1
    return stats


@app.websocket("/ws")
async def activity_stream(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        while True:
            activity = simulator.generate_activity()
            recent_logs.appendleft(activity)
            await websocket.send_json(activity)
            await asyncio.sleep(STREAM_INTERVAL_SECONDS)
    except WebSocketDisconnect:
        return
