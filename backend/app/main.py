from fastapi import FastAPI
from .routers import production_router

app = FastAPI(title="Gas Production API")

app.include_router(production_router, prefix="/api/production", tags=["Production"])

@app.get("/")
async def root():
    return {"message": "Welcome to Gas Production API"}
