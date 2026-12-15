
import chromadb

from .config import CHROMA_DIR, COLLECTION_NAME
from .embeddings import embed_texts


def get_collection():
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )


def build_index(chunks: list[dict], batch_size: int = 64) -> dict:
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = get_collection()
    dimension = 0

    for i in range(0, len(chunks), batch_size):
        batch = chunks[i:i + batch_size]
        vectors = embed_texts([c["text"] for c in batch])

        dimension = len(vectors[0])

        collection.add(
            ids=[c["id"] for c in batch],
            documents=[c["text"] for c in batch],
            metadatas=[c["metadata"] for c in batch],
            embeddings=vectors
        )

    return {
        "n_vectors": collection.count(),
        "dim": dimension
    }


def index_stats() -> dict:
    return {"n_vectors": get_collection().count()}
