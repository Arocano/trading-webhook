import logging
from typing import Any

from fastapi import APIRouter, Body, Request

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("")
async def receive_webhook(
    request: Request,
    payload: Any = Body(..., embed=False),
):
    """
    Recibe webhooks con payload de cualquier tipo (objeto, array, primitivo).
    No se valida schema; se acepta cualquier JSON válido.
    """
    # Log para inspección (headers útiles para firmas, etc.)
    logger.info(
        "Webhook recibido: content_type=%s, headers=%s",
        request.headers.get("content-type"),
        dict(request.headers),
    )
    logger.info("Payload recibido: %s", payload)

    # Aquí puedes añadir lógica: persistir, cola, notificar, etc.
    # Por ahora solo confirmamos recepción
    return {"received": True, "payload": payload}
