from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.websocket import router as websocket_router
from app.api.health import router as health_router
from app.api.interview import router as interview_router
from app.api.voice import router as voice_router

app = FastAPI(
    title="ARIES Backend",
    description="Automated Candidate Interview Evaluation System",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(interview_router)
app.include_router(websocket_router)
app.include_router(voice_router)


@app.get("/")
def root():
    return {
        "message": "ARIES backend is running",
        "status": "ok",
    }