from __future__ import annotations

import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Centralised application configuration loaded from environment variables."""

    def __init__(self) -> None:
        self.api_key: str = os.getenv("OPENAI_API_KEY", "")
        self.model: str = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
        self.max_tokens: int = int(os.getenv("OPENAI_MAX_TOKENS", "2048"))
        self.temperature: float = float(os.getenv("OPENAI_TEMPERATURE", "0"))
        self.top_p: float = float(os.getenv("OPENAI_TOP_P", "1.0"))
        self.prompt_template: str = os.getenv(
            "PROMPT_TEMPLATE", "Переформулируй текст:\n\n{text}"
        )

    def format_prompt(self, text: str) -> str:
        return self.prompt_template.format(text=text)
