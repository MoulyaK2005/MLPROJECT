from fastapi import APIRouter
from app.services.prediction_service import predict_next_15_days

router = APIRouter()

@router.get("/predict")
def predict():
    try:
        return predict_next_15_days()
    except Exception as e:
        return {
            "error": str(e)
        }