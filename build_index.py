from rag.document_loader import load_documents, list_documents
from rag.preprocess import preprocess_pages
from rag.chunking import chunk_documents
from rag.vector_store import build_index
from rag.config import CHUNK_SIZE, CHUNK_OVERLAP, EMBED_MODEL

if __name__ == "__main__":
    raw = load_documents()
    print("=== 1. DOCUMENTS CHARGÉS ===")
    for d in list_documents(raw):
        print(f"- {d['document']} : {d['pages']} pages")
    print(f"Total pages brutes : {len(raw)}")

    pages = preprocess_pages(raw)
    print(f"\n=== 2. APRÈS PRÉTRAITEMENT : {len(pages)} pages conservées ===")
    print("Extrait (page 1) :\n", pages[0]["text"][:600], "...")

    chunks = chunk_documents(pages)
    print(f"\n=== 3. CHUNKING : {len(chunks)} chunks "
          f"(chunk_size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP}, unité=caractères) ===")
    for c in chunks[:2]:
        print(f'\n[{c["id"]}] {c["metadata"]}\n{c["text"]}')

    stats = build_index(chunks)
    print(f"\n=== 4/5. INDEXATION : {stats['n_vectors']} vecteurs, dimension {stats['dim']} "
          f"(modèle {EMBED_MODEL}, Chroma/HNSW cosinus) ===")
