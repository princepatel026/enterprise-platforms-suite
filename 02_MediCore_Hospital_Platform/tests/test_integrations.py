"""Integration adapter unit tests."""
from __future__ import annotations

from app.integrations.ai_free_client import FreeAIProviderConfig
from app.integrations.ics_exporter import build_ics_event
from app.integrations.webhook_client import WebhookPayload


def test_webhook_signing_and_ics() -> None:
    payload = WebhookPayload(event_name="habit.created", module="habits", data={"id": 1})
    sig = payload.sign("secret-key")
    assert len(sig) == 64
    ics = build_ics_event("u1", "Standup", "20261224T090000Z", "20261224T091500Z")
    assert "BEGIN:VCALENDAR" in ics
    assert "SUMMARY:Standup" in ics
    cfg = FreeAIProviderConfig()
    assert isinstance(cfg.available_providers(), list)
