"""Centralized application configuration."""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent


@dataclass(frozen=True)
class PlatformSettings:
    """Immutable runtime settings for LogiTrack."""

    app_name: str = "LogiTrack SupplyChain Platform"
    version: str = "1.0.0"
    host: str = os.getenv("NEXUS_HOST", "127.0.0.1")
    port: int = int(os.getenv("NEXUS_PORT", "8006"))
    environment: str = os.getenv("NEXUS_ENV", "development")
    db_path: Path = Path(os.getenv("NEXUS_DB_PATH", str(BASE_DIR / "data" / "logitrack.db")))
    log_level: str = os.getenv("NEXUS_LOG_LEVEL", "INFO")
    default_page_size: int = 50
    max_page_size: int = 250
    api_prefix: str = "/api/v1"
    enable_audit_log: bool = True
    enable_event_bus: bool = True
    rate_limit_per_minute: int = 600


settings = PlatformSettings()
