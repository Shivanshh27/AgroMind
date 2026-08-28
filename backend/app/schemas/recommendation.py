from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime

class RecommendationRequest(BaseModel):
    farm_id: Optional[int] = None
    nitrogen: float = Field(..., ge=0, le=300)
    phosphorus: float = Field(..., ge=0, le=300)
    potassium: float = Field(..., ge=0, le=300)
    temperature: float = Field(..., ge=-10, le=60)
    humidity: float = Field(..., ge=0, le=100)
    ph: float = Field(..., ge=0, le=14)
    rainfall: float = Field(..., ge=0, le=2000)

class RecommendationResponse(BaseModel):
    id: Optional[int] = None
    recommended_crop: str
    confidence_score: float
    input_features: Dict[str, Any]
    xai_explanation: Dict[str, Any]
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
