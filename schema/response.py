from fastapi import FastAPI
from typing import Literal,Annotated
from pydantic import BaseModel

class PredictionResponse(BaseModel):
    predicted_category: str
    confidence: float | None = None

