from fastapi import FastAPI
from mangum import Mangum

from app.routes.order import router as order_router
from app.routes.payment import router as payment_router
from app.routes.webhook import router as webhook_router

TITLE="Payment Simulator"
APP_VERSION = "0.0.1"

app = FastAPI(title=TITLE, version=APP_VERSION)

app.include_router(order_router)
app.include_router(payment_router)
app.include_router(webhook_router)

@app.get("/")
def health():
    return {"message": TITLE, "status": "ok", "version": APP_VERSION}
# AWS Lambda handler
handler = Mangum(app)