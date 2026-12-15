
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Directories
DATA_DIR = BASE_DIR / "data" / "raw"
CHROMA_DIR = BASE_DIR / "chroma_db"

# ChromaDB
COLLECTION_NAME = "tourisme"

# Chunking
CHUNK_SIZE = 500
CHUNK_OVERLAP = 80

# Embeddings (Ollama)
EMBED_MODEL = "nomic-embed-text:latest"
OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"

# Retrieval
RETRIEVAL_K = 10
RERANK_TOP_K = 4

TOP_K = 4
MIN_SIMILARITY = 0.30

# LLM (Ollama)
LLM_MODEL = "qwen3:1.7b"
OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"


#reranking
RERANKER_MODEL = "cross-encoder/mmarco-mMiniLMv2-L12-H384-v1"
