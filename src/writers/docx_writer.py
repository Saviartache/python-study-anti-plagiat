from __future__ import annotations

from docx import Document

from src.writers.base import DocumentWriter


class DocxWriter(DocumentWriter):
    """Writes text chunks into a .docx document, one paragraph per chunk."""

    def write(self, chunks: list[str], output_path: str) -> None:
        document = Document()
        for chunk in chunks:
            document.add_paragraph(chunk)
        document.save(output_path)
