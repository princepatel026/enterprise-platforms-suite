"""Typed exception hierarchy shared across all layers."""
from __future__ import annotations


class NexusError(Exception):
    """Base platform error carrying an HTTP status code."""

    status_code: int = 400
    error_code: str = "NEXUS_ERROR"

    def __init__(self, message: str, details: dict | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.details = details or {}

    def to_dict(self) -> dict:
        return {"error": self.error_code, "detail": self.message, "details": self.details}


class NotFoundError(NexusError):
    status_code = 404
    error_code = "NOT_FOUND"


class ValidationError(NexusError):
    status_code = 422
    error_code = "VALIDATION_ERROR"


class ConflictError(NexusError):
    status_code = 409
    error_code = "CONFLICT"


class RateLimitError(NexusError):
    status_code = 429
    error_code = "RATE_LIMITED"
