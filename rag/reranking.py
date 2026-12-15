from .config import RERANKER_MODEL
from sentence_transformers import CrossEncoder


reranker = CrossEncoder(RERANKER_MODEL)


def rerank_chunks(question: str, chunks: list[dict]) -> list[dict]:
    if not chunks:
        return []

    # Create question-chunk pairs
    pairs = [
        (question, chunk["text"])
        for chunk in chunks
    ]

    # Calculate relevance scores
    scores = reranker.predict(pairs)

    # Add reranking score to each chunk
    reranked_chunks = []

    for chunk, score in zip(chunks, scores):
        reranked_chunks.append({
            **chunk,
            "rerank_score": float(score)
        })

    # Sort from highest to lowest relevance
    reranked_chunks.sort(
        key=lambda x: x["rerank_score"],
        reverse=True
    )

    return reranked_chunks
