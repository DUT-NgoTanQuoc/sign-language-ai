from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class LandmarkData(BaseModel):
    """Schema for landmark data from frontend"""
    type: str = "landmarks"
    data: List[float]
    timestamp: Optional[int] = None

class PredictionResponse(BaseModel):
    """Schema for prediction response"""
    type: str = "prediction"
    text: str
    raw_prediction: Optional[List[str]] = None

class ProcessingStatus(BaseModel):
    """Schema for processing status"""
    type: str = "processing"
    message: str = "Đang xử lý..."

class ErrorResponse(BaseModel):
    """Schema for error response"""
    type: str = "error"
    message: str