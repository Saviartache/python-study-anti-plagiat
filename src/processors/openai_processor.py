from __future__ import annotations

from openai import OpenAI

from src.config import Config
from src.processors.base import TextProcessor


class OpenAIProcessor(TextProcessor):
    """Rephrases text via the OpenAI Completions API."""

    def __init__(self, config: Config) -> None:
        self._client = OpenAI(api_key=config.api_key)
        self._config = config

    def process(self, text: str) -> str:
        completion = self._client.completions.create(
            model=self._config.model,
            prompt=self._config.format_prompt(text),
            max_tokens=self._config.max_tokens,
            temperature=self._config.temperature,
            top_p=self._config.top_p,
        )
        return completion.choices[0].text.strip()
