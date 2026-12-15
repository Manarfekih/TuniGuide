# TuniGuide  — Assistant documentaire RAG pour le tourisme tunisien

TuniGuide est une application de question-réponse basée sur le **Retrieval-Augmented Generation (RAG)**. Elle permet de poser des questions sur le patrimoine culturel et historique tunisien à partir d'un corpus de documents UNESCO.

L'application utilise des modèles d'IA locaux pour rechercher les informations pertinentes, générer des réponses contextualisées et citer les sources utilisées (document et numéro de page).

## Architecture du projet

Le pipeline RAG est organisé en plusieurs étapes :

| Étape | Fichier | Fonction principale |
|---|---|---|
| 1. Document Loading | `rag/document_loader.py` | `load_documents()` |
| 2. Preprocessing | `rag/preprocess.py` | `clean_text()`, `preprocess_pages()` |
| 3. Chunking & Metadata | `rag/chunking.py` | `chunk_documents()` |
| 4. Embeddings | `rag/embeddings.py` | `embed_texts()`, `embed_query()` |
| 5. Vector Storage & Indexing | `rag/vector_store.py` | `build_index()`, `get_collection()` |
| 6. Semantic Retrieval | `rag/retrieval.py` | `retrieve()` |
| 7. Reranking | `rag/reranking.py` | `rerank_chunks()` |
| 8. Context Augmentation | `rag/prompt_template.py` | `build_prompt()` |
| 9. Answer Generation | `rag/generation.py` | `answer_question()` |

## RAG Pipeline

The application follows a two-stage retrieval approach:

1. **Document Loading:** Extracts text page by page from PDF documents using PyMuPDF.
2. **Preprocessing:** Cleans extracted text by removing unnecessary line breaks, page numbers, soft hyphens and other extraction artifacts.
3. **Chunking:** Splits documents into smaller overlapping passages using LangChain's `RecursiveCharacterTextSplitter`.
4. **Embedding Generation:** Converts document passages and user questions into vector representations using Ollama's embedding model.
5. **Vector Storage:** Stores embeddings, text and metadata in a persistent ChromaDB collection.
6. **Semantic Retrieval:** Retrieves the 10 most relevant candidate chunks using cosine similarity.
7. **Reranking:** Uses a multilingual Cross-Encoder to evaluate question–chunk relevance and reorder the retrieved candidates.
8. **Context Augmentation:** Builds a prompt containing the selected passages, their source filenames and page numbers.
9. **Answer Generation:** Uses a local Qwen model through Ollama to generate a grounded answer with source citations.

Only the best 4 reranked chunks are sent to the LLM by default. This number can be adjusted through the Streamlit interface.

## Technical Choices

| Component | Technology | Purpose |
|---|---|---|
| PDF Extraction | PyMuPDF | Extracts text page by page |
| Text Splitting | LangChain Text Splitters | Recursive chunking with overlap |
| Embeddings | `nomic-embed-text` | Generates 768-dimensional embeddings |
| Vector Database | ChromaDB | Persistent vector storage and cosine similarity search |
| Reranking | Sentence Transformers Cross-Encoder | Improves the relevance ordering of retrieved passages |
| Reranking Model | `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` | Multilingual relevance scoring |
| LLM | `qwen3:1.7b` | Generates answers from retrieved context |
| Model Runtime | Ollama | Runs embedding and generation models locally |
| Interface | Streamlit | Interactive question-answering interface |

### Retrieval Configuration

The main parameters are defined in `rag/config.py`:

| Parameter | Value | Description |
|---|---:|---|
| `CHUNK_SIZE` | 500 | Maximum chunk size in characters |
| `CHUNK_OVERLAP` | 80 | Overlap between consecutive chunks |
| `RETRIEVAL_K` | 10 | Initial number of retrieved candidates |
| `RERANK_TOP_K` | 4 | Number of chunks retained after reranking |
| `MIN_SIMILARITY` | 0.30 | Minimum cosine similarity threshold |

## Project Structure

```text
rag-tourisme/
│
├── data/
│   └── raw/                  # UNESCO PDF documents
│
├── rag/
│   ├── config.py
│   ├── document_loader.py
│   ├── preprocess.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retrieval.py
│   ├── reranking.py
│   ├── prompt_template.py
│   └── generation.py
│
├── tests/
│   ├── test_retrieval.py
│   ├── test_generation.py
│   └── test_reranking.py
│
├── data/
├── app.py
├── build_index.py
├── requirements.txt
└── README.md
```

## Corpus

The knowledge base contains four UNESCO World Heritage documents about Tunisia.

| Document | Pages | UNESCO Source |
|---|---:|---|
| Carthage Heritage | 7 | https://whc.unesco.org/en/list/37 |
| Djerba Heritage | 8 | https://whc.unesco.org/en/list/1640/ |
| El Jem Heritage | 6 | https://whc.unesco.org/en/list/38 |
| Medina of Tunis Heritage | 7 | https://whc.unesco.org/en/list/36 |
| **Total** | **28** | **4 PDF documents** |

The corpus is stored in `data/raw/`.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <URL_DU_DEPOT>
cd rag-tourisme
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and configure Ollama

Install Ollama from https://ollama.com/.

Download the required models:

```bash
ollama pull nomic-embed-text
ollama pull qwen3:1.7b
```

Ensure that the Ollama server is running:

```bash
ollama serve
```

The Cross-Encoder model is downloaded automatically from Hugging Face the first time it is loaded through Sentence Transformers.

No external LLM API key is required.

## Running the Application

### 1. Build the vector index

From the project root:

```bash
python build_index.py
```

This executes the document loading, preprocessing, chunking, embedding generation and indexing stages.

The resulting ChromaDB index is stored locally in `chroma_db/`.

### 2. Launch the Streamlit interface

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

### 3. Run the tests

Execute the tests individually:

```bash
python -m tests.test_retrieval
python -m tests.test_reranking
python -m tests.test_generation
```

## Features

- **Document-based Question Answering:** Answers questions using the indexed UNESCO documents.
- **Semantic Search:** Retrieves relevant passages based on embedding similarity.
- **Cross-Encoder Reranking:** Refines the ordering of retrieved passages before generation.
- **Source Citations:** Provides document filenames and page references.
- **Abstention Mechanism:** Returns an insufficient-information message when retrieval or the LLM indicates that the available context cannot support an answer.
- **Interactive Interface:** Streamlit chat interface with configurable final Top-K.
- **Diagnostic Mode:** Displays selected chunks, original similarity scores and reranking scores.
- **Session History:** Maintains the conversation during the current Streamlit session.
- **Index Management:** Allows rebuilding the knowledge base directly from the interface.

## Limitations

- Answers are limited to the information available in the indexed documents.
- Multi-document questions requiring the synthesis of information from several unrelated passages may not always be answered successfully.
- Similarity scores and reranking scores are relevance indicators, not guarantees of factual correctness.
- The quality of generated answers depends on document extraction, retrieval relevance and LLM generation.

## License and Sources

The indexed documents originate from the UNESCO World Heritage Centre website. Refer to the original document pages for their respective source information and licensing conditions.

