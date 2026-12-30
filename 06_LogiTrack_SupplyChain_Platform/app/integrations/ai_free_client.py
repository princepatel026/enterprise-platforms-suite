"""Optional free-tier LLM API adapter (Gemini / Groq / OpenRouter)."""
from __future__ import annotations

import os


class FreeAIProviderConfig:
    """Reads free API keys from environment variables without bundling local models."""

    def __init__(self) -> None:
        self.gemini_key = os.getenv("GEMINI_API_KEY", "")
        self.groq_key = os.getenv("GROQ_API_KEY", "")
        self.openrouter_key = os.getenv("OPENROUTER_API_KEY", "")

    def available_providers(self) -> list[str]:
        providers: list[str] = []
        if self.gemini_key:
            providers.append("gemini")
        if self.groq_key:
            providers.append("groq")
        if self.openrouter_key:
            providers.append("openrouter")
        return providers

    def is_configured(self) -> bool:
        return bool(self.available_providers())
