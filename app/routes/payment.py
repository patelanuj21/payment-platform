from fastapi import APIRouter, Header
from app.storage.store import orders, idempotency_store
from app.utils.logger import logger

router = APIRouter()

@router.post("/orders/{order_id}/capture")
def capture_payment(order_id: str, idempotency_key: str = Header(None)):

    if idempotency_key and idempotency_key in idempotency_store:
        logger.info("[IDEMPOTENCY HIT]")
        return idempotency_store[idempotency_key]

    order = orders.get(order_id)

    if not order:
        return {"error": "Order not found"}

    # Simulate payment success
    order["status"] = "CAPTURED"

    response = {
        "order_id": order_id,
        "status": "CAPTURED"
    }

    if idempotency_key:
        idempotency_store[idempotency_key] = response

    logger.info(f"[PAYMENT CAPTURED] {response}")

    return response