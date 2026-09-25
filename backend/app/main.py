from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "../../.env"))

from backend.app.api.routes.query import router as query_router

app = FastAPI(
    title="Kovai CivicGuide API",
    description="AI-Powered Municipal Bylaw & Permit Navigator — grounded in official Tamil Nadu government documents.",
    version="1.0.0",
)

# Allow React dev servers
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(query_router, prefix="/api/v1")


@app.get("/", tags=["Status"])
async def root():
    return {"status": "ok", "service": "Kovai CivicGuide API"}


@app.get("/api/v1/health", tags=["Status"])
async def health():
    return {"status": "ok", "service": "Kovai CivicGuide API"}
