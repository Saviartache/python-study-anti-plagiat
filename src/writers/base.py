from __future__ import annotations

from abc import ABC, abstractmethod


class DocumentWriter(ABC):
    """Abstract base class for writing processed text chunks to a file."""

    @abstractmethod
    def write(self, chunks: list[str], output_path: str) -> None:
        """Write *chunks* into a document at *output_path*."""
