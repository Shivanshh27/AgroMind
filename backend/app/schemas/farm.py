from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class FarmCreate(BaseModel):
    farm_name: str = Field(..., min_length=2, max_length=100)
    location: str = Field(..., min_length=2, max_length=100)
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    acreage: float = Field(default=1.0, gt=0)
    soil_type: Optional[str] = "Loamy"

class FarmOut(BaseModel):
    id: int
    user_id: int
    farm_name: str
    location: str
    latitude: Optional[float]
    longitude: Optional[float]
    acreage: float
    soil_type: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
