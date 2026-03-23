from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router

app = FastAPI(
    title="MedAssist AI Triage Engine",
    description="AI-powered healthcare triage classifier — BERT + Rule-based hybrid",
    version="2.0"
)

# -----------------------------------------------
# CORS — Allow Node.js backend to call this API
# -----------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5000",   # Node.js backend
        "http://localhost:3000",   # React frontend (direct calls)
        "http://localhost:5173",   # Vite dev server
        "*",                       # Allow all in development
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "service": "MedAssist AI Triage Engine",
        "version": "2.0",
        "status":  "running",
        "docs":    "/docs"
    }


@app.get("/health")
def health_check():
    return {
        "status":  "ok",
        "service": "MedAssist AI",
        "version": "2.0"
    }
