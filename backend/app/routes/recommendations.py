from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.schemas.recommendation import RecommendationRequest, RecommendationResponse
from app.ml.inference import predict_crop_recommendation

router = APIRouter()

@router.post("/crop", response_model=RecommendationResponse)
def get_recommendation(req: RecommendationRequest, db: Session = Depends(get_db)):
    result = predict_crop_recommendation(
        n=req.nitrogen,
        p=req.phosphorus,
        k=req.potassium,
        temp=req.temperature,
        humidity=req.humidity,
        ph=req.ph,
        rain=req.rainfall
    )
    return result
