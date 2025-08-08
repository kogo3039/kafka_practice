# backend/app/schemas.py
from pydantic import BaseModel
from datetime import datetime

class OrderCreate(BaseModel):
    user_id: str
    item: str

class OrderResponse(BaseModel):
    id: int
    user_id: str
    item: str
    status: str
    created_at: datetime