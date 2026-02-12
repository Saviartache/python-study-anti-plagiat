from __future__ import annotations

from src.readers.base import DocumentReader
from src.processors.base import TextProcessor
from src.writers.base import DocumentWriter


class App:
    """Pipeline orchestrator: read → process → write.

    Depends only on abstractions (DIP), making it easy to swap
    any component without touching the orchestration logic.
    """

    def __init__(
        self,
        reader: DocumentReader,
        processor: TextProcessor,
        writer: DocumentWriter,
    ) -> None:
        self._reader = reader
        self._processor = processor
        self._writer = writer

    def run(self, input_path: str, output_path: str) -> None:
        chunks = self._reader.read(input_path)
        processed: list[str] = []

        for chunk in chunks:
            result = self._processor.process(chunk)
            print(result)
            processed.append(result)

        self._writer.write(processed, output_path)
