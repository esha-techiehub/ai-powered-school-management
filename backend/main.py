import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes_auth import router as auth_router
from .routes_academics import router as academics_router

app = FastAPI(title="Hanuman School Backend")

_cors_default = "http://localhost:5173,http://127.0.0.1:5173,http://localhost:8080,http://127.0.0.1:8080"
_cors_raw = os.getenv("CORS_ORIGINS", _cors_default)
allow_origins = [o.strip() for o in _cors_raw.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(academics_router)


@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "hanuman-school-backend"}


@app.get("/")
async def root():
    return {"message": "Hanuman School API"}

