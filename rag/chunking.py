
from langchain_text_splitters import RecursiveCharacterTextSplitter

from .config import CHUNK_SIZE, CHUNK_OVERLAP


def chunk_documents(pages: list[dict]) -> list[dict]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = []

    for page in pages:
        pieces = splitter.split_text(page["text"])

        for i, text in enumerate(pieces):
            chunks.append({
                "id": f'{page["source"]}_p{page["page"]}_c{i}',
                "text": text,
                "metadata": {
                    "source": page["source"],
                    "page": page["page"],
                    "chunk_index": i
                }
            })

    return chunks
