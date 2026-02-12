from __future__ import annotations

import docx2txt

from src.readers.base import DocumentReader


class DocxReader(DocumentReader):
    """Reads a .docx file and splits its content into paragraphs."""

    def __init__(self, separator: str = "\n\n") -> None:
        self._separator = separator

    def read(self, file_path: str) -> list[str]:
        raw_text = docx2txt.process(file_path)
        return [
            chunk.strip()
            for chunk in raw_text.split(self._separator)
            if chunk.strip()
        ]
