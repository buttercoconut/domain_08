from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime
from ..models.production_data import ProductionData
from ..services.predictor import ProductionPredictor

router = APIRouter()

# In-memory store for demo purposes
production_db: List[ProductionData] = []
predictor = ProductionPredictor()

@router.post("/data", response_model=ProductionData)
async def ingest_data(data: ProductionData):
    production_db.append(data)
    return data

@router.get("/predict", response_model=float)
async def predict_production(timestamp: datetime):
    if not production_db:
        raise HTTPException(status_code=404, detail="No data available for prediction")
    # Train on all data for demo; in production use incremental training
    predictor.train([d.dict() for d in production_db])
    return predictor.predict(timestamp)
