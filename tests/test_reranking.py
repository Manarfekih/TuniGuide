
from rag.retrieval import retrieve
from rag.reranking import rerank_chunks

question = "When was Carthage founded?"

# Stage 1: Retrieve 
chunks = retrieve(question, k=10)

print(f"\nRetrieved {len(chunks)} chunks")

# Stage 2: Rerank
reranked = rerank_chunks(question, chunks)

print("\nRERANKED RESULTS")

for i, chunk in enumerate(reranked, start=1):
    print(f"\nRank {i}")
    print(f"Source: {chunk['source']}")
    print(f"Page: {chunk['page']}")
    print(f"Original similarity: {chunk['score']}")
    print(f"Reranking score: {chunk['rerank_score']:.4f}")
    print(f"Text: {chunk['text'][:200]}")
