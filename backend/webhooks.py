

import logging
import secrets
from typing import Dict, Any

from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel

from app.config import get_settings
from app.dependencies import DbSession
from app.services.revenuecat import RevenueCatService


settings = get_settings()
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/rc", tags=["Revenue Cat"])


# =============================================================================
# Models
# =============================================================================

class WebhookPayload(BaseModel):
    """
    Docs: https://www.revenuecat.com/docs/integrations/webhooks/sample-events
    """
    api_version: str
    event: Dict[str, Any]


# =============================================================================
# Authorization
# =============================================================================

async def verify_authorization(authorization: str = Header(None)):
    """Verify RevenueCat webhook authorization header."""
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing Authorization Header")

    if not secrets.compare_digest(authorization, settings.revenuecat_webhook_secret):
        raise HTTPException(status_code=403, detail="Invalid authorization token")

    return authorization


# =============================================================================
# Webhook Endpoint
# =============================================================================

@router.post("/webhook", status_code=200)
async def revenue_cat_webhook(
    payload: WebhookPayload,
    db: DbSession,
    _: str = Depends(verify_authorization),
):
    try:
        rc_service = RevenueCatService(db)
        rc_service.process_event(payload.event)

    except Exception as e:
        logger.error(f"Webhook processing error: {e}")
        # Always return 200 to prevent RevenueCat from retrying
        # Errors are logged for investigation

    return {"status": "success"}
