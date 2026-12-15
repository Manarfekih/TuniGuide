from .config import EMBED_MODEL, OLLAMA_EMBED_URL
import requests



def embed_texts(texts: list[str]) -> list[list[float]]:
    response = requests.post(
        OLLAMA_EMBED_URL,
        json={
            "model": EMBED_MODEL,
            "input": [f"search_document: {text}" for text in texts],
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["embeddings"]


def embed_query(question: str) -> list[float]:
    response = requests.post(
        OLLAMA_EMBED_URL,
        json={
            "model": EMBED_MODEL,
            "input": f"search_query: {question}",
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["embeddings"][0]
