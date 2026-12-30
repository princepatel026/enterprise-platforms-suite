"""Security, sanitization, and hashing helpers."""
from __future__ import annotations

import hashlib
import hmac
import re
import secrets


SAFE_TEXT_RE = re.compile(r"[<>]")


def generate_token(nbytes: int = 24) -> str:
    return secrets.token_urlsafe(nbytes)


def sha256_digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def verify_digest(text: str, expected: str) -> bool:
    return hmac.compare_digest(sha256_digest(text), expected)


def sanitize_text(value: str) -> str:
    """Strip angle brackets to prevent basic HTML injection."""
    return SAFE_TEXT_RE.sub("", value).strip()


def mask_secret(value: str, visible: int = 4) -> str:
    if len(value) <= visible:
        return "*" * len(value)
    return "*" * (len(value) - visible) + value[-visible:]
