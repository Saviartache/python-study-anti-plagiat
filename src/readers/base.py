from __future__ import annotations

from abc import ABC, abstractmethod


class DocumentReader(ABC):
    """Abstract base class for reading documents and returning text chunks."""

    @abstractmethod
    def read(self, file_path: str) -> list[str]:
        """Read *file_path* and return a list of text chunks."""
