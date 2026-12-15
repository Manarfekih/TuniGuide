
from pathlib import Path
import pymupdf
from .config import DATA_DIR


def load_documents(data_dir: Path = DATA_DIR) -> list[dict]:
    pages = []

    for file in Path(data_dir).iterdir():
        if file.suffix.lower() == ".pdf":
            with pymupdf.open(file) as pdf:
                for i, page in enumerate(pdf, 1):
                    pages.append({
                        "text": page.get_text(),
                        "source": file.name,
                        "page": i
                    })

        elif file.suffix.lower() in [".txt", ".md"]:
            pages.append({
                "text": file.read_text(encoding="utf-8"),
                "source": file.name,
                "page": 1
            })

    return pages


def list_documents(pages: list[dict]) -> list[dict]:
    summary = {}

    for page in pages:
        name = page["source"]
        summary[name] = summary.get(name, 0) + 1

    return [
        {"document": name, "pages": count}
        for name, count in summary.items()
    ]
