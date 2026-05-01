from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    mode: str = "mock"
    base_url: str = "https://api.openai.com/v1"
    api_key: str = ""
    model: str = "gpt-4.1-mini"
    max_file_chars: int = 12000
    max_repair_rounds: int = 2


def load_settings() -> Settings:
    load_dotenv()
    return Settings(
        mode=os.getenv("AI_AGENT_MODE", "mock"),
        base_url=os.getenv("AI_BASE_URL", "https://api.openai.com/v1"),
        api_key=os.getenv("AI_API_KEY", ""),
        model=os.getenv("AI_MODEL", "gpt-4.1-mini"),
        max_file_chars=int(os.getenv("AI_AGENT_MAX_FILE_CHARS", "12000")),
        max_repair_rounds=int(os.getenv("AI_AGENT_MAX_REPAIR_ROUNDS", "2")),
    )
