from __future__ import annotations

from abc import ABC, abstractmethod


class TextProcessor(ABC):
    """Abstract base class for processing (rephrasing) a single text chunk."""

    @abstractmethod
    def process(self, text: str) -> str:
        """Accept *text* and return its processed version."""
