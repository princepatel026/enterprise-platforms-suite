"""Webhook payload builder and signature helper."""
from __future__ import annotations

import hashlib
import hmac
import json
from dataclasses import dataclass


@dataclass(frozen=True)
class WebhookPayload:
    event_name: str
    module: str
    data: dict

    def to_json(self) -> str:
        return json.dumps(
            {"event": self.event_name, "module": self.module, "data": self.data},
            sort_keys=True,
        )

    def sign(self, secret: str) -> str:
        return hmac.new(
            secret.encode("utf-8"),
            self.to_json().encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
