from fastapi import APIRouter
from pydantic import BaseModel, Field, field_validator
from uuid import uuid4
from app.storage.store import orders
from app.utils.logger import logger

router = APIRouter()

class CreateOrderRequest(BaseModel):
    merchant_id: str = Field(..., examples=["merchant_abc123"])
    amount: float = Field(..., gt=0, examples=[99.99])

    @field_validator("merchant_id")
    @classmethod
    def merchant_id_not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("merchant_id must not be blank")
        return v

@router.post("/orders", status_code=201)
def create_order(payload: CreateOrderRequest):
    order_id = str(uuid4())

    order = {
        "order_id": order_id,
        "merchant_id": payload.merchant_id,
        "amount": payload.amount,
        "status": "CREATED"
    }

    orders[order_id] = order

    logger.info(f"[CREATE ORDER] {order}")

    return order
