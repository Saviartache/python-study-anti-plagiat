from src.config import Config
from src.readers import DocxReader
from src.processors import OpenAIProcessor
from src.writers import DocxWriter
from src.app import App


def main() -> None:
    config = Config()

    reader = DocxReader()
    processor = OpenAIProcessor(config)
    writer = DocxWriter()

    app = App(reader, processor, writer)
    app.run(input_path="text.docx", output_path="demo.docx")


if __name__ == "__main__":
    main()
