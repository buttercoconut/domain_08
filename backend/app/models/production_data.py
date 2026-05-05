from pydantic import BaseModel
from datetime import datetime

class ProductionData(BaseModel):
    facility_id: str
    timestamp: datetime
    production_rate: float  # m3/h
    temperature: float  # °C
    pressure: float  # kPa
    flow_rate: float  # m3/h
    status: str  # e.g., "operational", "maintenance"
