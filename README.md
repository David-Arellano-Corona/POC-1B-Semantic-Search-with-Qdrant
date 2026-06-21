# POC 1B — Semantic Search with Qdrant

This project is part of my AI/NLP/LLM Engineering learning roadmap.

The objective of this Proof of Concept (POC) is to migrate a semantic search engine from an in-memory vector store to Qdrant, understanding how modern Vector Databases support Retrieval systems used in RAG architectures and enterprise AI solutions.

The project uses Sentence Transformers to generate embeddings and Qdrant as the vector storage layer.

## Architecture

```text
User Query
      │
      ▼
Sentence Transformer
(all-MiniLM-L6-v2)
      │
      ▼
Embedding Vector
      │
      ▼
Qdrant Collection
      │
      ▼
Top-K Retrieval
      │
      ▼
Relevant Documents
```

## Learning Goals

This POC focuses on understanding:

- Vector Databases
- Qdrant Collections
- Points
- Payloads
- Embeddings Storage
- Top-K Retrieval
- Metadata Filtering
- Semantic Search
- Retrieval Foundations for RAG

## Technologies

- Python
- Sentence Transformers
- all-MiniLM-L6-v2
- Qdrant
- Docker
- NumPy
- Clean Architecture

## Project Structure

```text
app/
├── domain/
│   └── document.py
│
├── application/
│   ├── embedding_model.py
│   ├── vector_store.py
│   └── search_engine.py
│
├── infrastructure/
│   ├── sentence_transformer_embedding_model.py
│   └── qdrant_vector_store.py
│
├── inspect_collection.py
├── manage_points.py
└── main.py
```

## Key Concepts Learned

### What is stored inside Qdrant?

Each document is stored as a Point:

- id
- vector
- payload

Example:

{
  "id": 1,
  "vector": [...],
  "payload": {
    "text": "I cannot access my account",
    "category": "support"
  }
}

## Semantic Search

Example query:

```text
I cannot access my account
```

Retrieved results:

```text
The application does not allow me to log in
I forgot my password
```

The search is based on semantic similarity instead of exact keyword matching.

## Metadata Filtering

Example:

```python
filters={
    "category": "support"
}
```

Qdrant combines:

- Vector Similarity Search
- Payload Filtering

This is a common requirement in enterprise Retrieval systems.

## POC 1A vs POC 1B

| Feature | In-Memory Store | Qdrant |
|----------|----------|----------|
| Persistence | ❌ | ✅ |
| Top-K Retrieval | Manual | Native |
| Metadata Filters | Manual | Native |
| Scalability | Limited | High |
| Vector Indexing | ❌ | ✅ |
| Enterprise Ready | ❌ | ✅ |

## Future Enterprise Architecture

This POC represents the Retrieval layer used by modern RAG systems.

Future pipeline:

Whisper
↓
Transcription
↓
Chunking
↓
Embeddings
↓
Qdrant
↓
Retrieval
↓
LLM
↓
Call Center QA

## Run Locally

### Start Qdrant

```bash
docker compose up -d
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run indexing and search

```bash
python -m app.main
```

### Inspect stored points

```bash
python -m app.inspect_collection
```

### Point management

```bash
python -m app.manage_points
```

---

Built as part of my journey toward AI/NLP/LLM Engineering.

SM