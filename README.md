# 📰 News Semantic Search Engine

> A semantic search engine for news articles powered by **Endee** — a high-performance open-source vector database.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)](https://python.org)
[![Endee](https://img.shields.io/badge/Vector%20DB-Endee-orange)](https://endee.io)
[![License](https://img.shields.io/badge/License-Apache%202.0-green)](LICENSE)

---

## 📖 Project Overview & Problem Statement

Traditional keyword search fails users who search *by meaning* rather than exact words.

If a user types **"global warming solutions"**, a keyword engine might miss articles about *"climate action"* or *"renewable energy transition"* — even though they are highly relevant. This is because keyword search matches strings, not concepts.

**Semantic search** solves this by converting text into mathematical vectors (embeddings) that capture meaning. Articles and queries that are *semantically similar* end up close together in high-dimensional space, regardless of the exact words used.

This project builds a full semantic search pipeline for news articles using:
- **[Sentence Transformers](https://www.sbert.net/)** to convert text into dense vector embeddings
- **[Endee](https://endee.io)** as the vector database to store and search those embeddings at speed

---

## 🏗️ System Design & Technical Approach

```
┌─────────────────────────────────────────────────────────────────┐
│                        INDEXING PIPELINE                         │
│                                                                   │
│  News Articles ──► Sentence Transformer ──► Embeddings ──► Endee │
│  (title + body)     (all-MiniLM-L6-v2)      (384-dim)    Index  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                         QUERY PIPELINE                           │
│                                                                   │
│  User Query ──► Sentence Transformer ──► Query Vector            │
│                                               │                   │
│                                               ▼                   │
│                                    Endee cosine search            │
│                                               │                   │
│                                               ▼                   │
│                                    Top-K similar articles         │
└─────────────────────────────────────────────────────────────────┘
```

### Key Components

| Component | Technology | Role |
|---|---|---|
| Embedding model | `all-MiniLM-L6-v2` | Converts text → 384-dimensional float vectors |
| Vector database | Endee | Stores and retrieves vectors using HNSW index |
| Similarity metric | Cosine similarity | Measures angle between vectors (best for text) |
| Precision | INT8 | Quantised storage — 4× smaller, <1% accuracy loss |
| Interface | CLI (Python) | Interactive terminal search REPL |

### Why Endee?

- **Single-node scale**: handles up to 1 billion vectors on one machine
- **HNSW indexing**: approximate nearest-neighbour search in milliseconds
- **Open source**: Apache 2.0 — free to use, inspect, and modify
- **Python SDK**: clean, Pythonic API with `upsert` and `query` methods
- **Docker-first**: zero-dependency setup with one `docker compose up` command

---

## 🔎 How Endee Is Used

### 1. Create an Index

An *index* is like a table in a regular database — it stores your vectors alongside metadata.

```python
from endee import Endee, Precision

client = Endee()               # Connect to localhost:8080
client.create_index(
    name="news_articles",
    dimension=384,             # Must match your embedding model's output size
    space_type="cosine",       # Similarity metric
    precision=Precision.INT8   # Compact quantised storage
)
```

### 2. Upsert Vectors

Each record has an `id`, a `vector`, and optional `meta` fields that are returned with search results.

```python
index = client.get_index("news_articles")

index.upsert([
    {
        "id":     "tech_001",
        "vector": [0.12, -0.34, ...],   # 384-dimensional float list
        "meta": {
            "title":    "OpenAI Releases GPT-5",
            "category": "technology",
            "source":   "TechCrunch",
        }
    }
])
```

### 3. Query

Encode the user's search query with the same model, then ask Endee for the closest vectors.

```python
query_vector = model.encode(["AI breakthroughs"])[0].tolist()

results = index.query(vector=query_vector, top_k=5)

for hit in results:
    print(hit.id, hit.similarity, hit.meta["title"])
```

---

## 📂 Project Structure

```
news-semantic-search/
│
├── main.py                    # ← Entry point: run this to start
├── requirements.txt           # Python dependencies
├── README.md
│
├── src/
│   ├── __init__.py
│   └── search_engine.py       # Core NewsSearchEngine class
│
├── data/
│   ├── __init__.py
│   └── sample_articles.py     # 30 sample news articles (6 categories)
│
└── tests/
    ├── __init__.py
    └── test_search_engine.py  # Unit tests (mock-based, no DB needed)
```

---

## ⚙️ Setup & Execution

### Prerequisites

- Python 3.9 or later
- Docker & Docker Compose (for Endee)
- ~500 MB disk space (for the embedding model)

---

### Step 1 — Clone the Forked Repository

```bash
# Clone YOUR fork (replace <your-username> with your GitHub username)
git clone https://github.com/<your-username>/endee.git
cd endee
```

---

### Step 2 — Start the Endee Vector Database

The easiest way is via Docker:

```bash
# Create a docker-compose.yml in a new directory
mkdir endee-server && cd endee-server

cat > docker-compose.yml << 'EOF'
services:
  endee:
    image: endeeio/endee-server:latest
    container_name: endee-server
    ports:
      - "8080:8080"
    environment:
      NDD_NUM_THREADS: 0
      NDD_AUTH_TOKEN: ""
    volumes:
      - endee-data:/data
    restart: unless-stopped

volumes:
  endee-data:
EOF

docker compose up -d
```

Verify it's running:

```bash
curl http://localhost:8080/api/v1/index/list
# Expected: {"indexes":[]}
```

---

### Step 3 — Set Up the Python Project

```bash
# Navigate to the news-semantic-search project
cd news-semantic-search

# (Recommended) Create a virtual environment
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

> ℹ️ The first run will download the `all-MiniLM-L6-v2` model (~90 MB). This is cached locally for all future runs.

---

### Step 4 — Run the Application

```bash
python main.py
```

You will see:

1. The model loading and connecting to Endee
2. 30 articles being indexed
3. Demo queries running with semantic results
4. An interactive prompt where you can type your own queries

**Example session:**

```
📰  News Semantic Search Engine
     Powered by Endee Vector Database

[1/3] Loading sentence-transformer model …
[2/3] Connecting to Endee …
[3/3] Setting up index …
✅  Search engine ready!

🔍  Query: "renewable energy and solar power"
════════════════════════════════════════════════════════════
  #1  [ENVIRONMENT]  Score: 0.9312
       📰  Solar Power Breaks Global Record, Now Cheapest Energy Ever
       📡  Source: IEA

  #2  [ENVIRONMENT]  Score: 0.8741
       📰  Wind Farm Off Scotland Coast to Power 2 Million Homes
       📡  Source: BBC

  #3  [ENVIRONMENT]  Score: 0.8109
       📰  Electric Vehicles Surpass 20% of New Car Sales Globally
       📡  Source: BloombergNEF
```

---

### Step 5 — Run Tests

```bash
python -m pytest tests/ -v
```

Tests use mocks and do **not** require Endee to be running.

---

## 🧑‍💻 How to Extend This Project

| Idea | How |
|---|---|
| Use real news | Plug in [NewsAPI](https://newsapi.org/) or parse an RSS feed |
| Larger model | Swap `all-MiniLM-L6-v2` for `all-mpnet-base-v2` for better accuracy |
| Add a web UI | Wrap `search_engine.py` in a [FastAPI](https://fastapi.tiangolo.com/) endpoint and build a simple HTML front end |
| Hybrid search | Combine Endee vector search with Endee's built-in BM25 for keyword+semantic results |
| Multilingual | Use `paraphrase-multilingual-MiniLM-L12-v2` for non-English articles |

---

## 📦 Dependencies

| Package | Version | Purpose |
|---|---|---|
| `endee` | latest | Endee Python SDK |
| `sentence-transformers` | ≥2.7.0 | Text embedding model |
| `torch` | ≥2.2.0 | Required by sentence-transformers |

---

## 📜 License

This project is licensed under the **Apache License 2.0** — the same licence as the Endee vector database itself.

---

## 🙏 Acknowledgements

- [Endee](https://endee.io) — for providing a fast, open-source vector database
- [Sentence Transformers](https://www.sbert.net/) — for accessible, high-quality text embeddings
- [Hugging Face](https://huggingface.co) — for hosting the `all-MiniLM-L6-v2` model
