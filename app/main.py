from fastapi import FastAPI

from app.routers import webhooks

app = FastAPI(
    title="Trading Webhook",
    description="API para recibir webhooks de trading",
    version="0.1.0",
)

app.include_router(webhooks.router, prefix="/webhook", tags=["webhook"])


@app.get("/health")
async def health():
    """Comprueba que el servicio está en marcha."""
    return {"status": "ok"}
