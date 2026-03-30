from fastapi import APIRouter
from app.storage.store import orders
from app.utils.logger import logger

router = APIRouter()

@router.post("/webhooks")
def webhook(event: dict):
    order_id = event.get("order_id")

    if order_id in orders:
        orders[order_id]["status"] = "COMPLETED"

        logger.info(f"[WEBHOOK RECEIVED] Order {order_id} completed")

        return {"status": "updated"}

    return {"error": "Order not found"}