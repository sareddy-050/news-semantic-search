"""
News Semantic Search Engine
============================
This is the core search engine module.
It handles:
  - Connecting to the Endee vector database
  - Creating an index to store article vectors
  - Encoding news articles into vector embeddings
  - Upserting (inserting/updating) vectors into Endee
  - Querying for semantically similar articles
"""

from endee import Endee, Precision
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Any


# ──────────────────────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────────────────────

INDEX_NAME   = "news_articles"     # Name of the Endee index
DIMENSION    = 384                 # Output size of the embedding model
SPACE_TYPE   = "cosine"            # Use cosine similarity (best for text)
MODEL_NAME   = "all-MiniLM-L6-v2" # Lightweight but powerful sentence model


# ──────────────────────────────────────────────────────────────────────────────
# NewsSearchEngine class
# ──────────────────────────────────────────────────────────────────────────────

class NewsSearchEngine:
    """
    A semantic search engine for news articles backed by Endee vector database.

    Usage:
        engine = NewsSearchEngine()
        engine.index_articles(articles)
        results = engine.search("climate change renewable energy", top_k=5)
    """

    def __init__(self, endee_token: str = "", endee_url: str = None):
        """
        Initialise the search engine.

        Args:
            endee_token: Optional auth token if your Endee server uses one.
                         Leave empty ("") for local development with no auth.
            endee_url:   Optional custom URL (e.g. "http://0.0.0.0:8081/api/v1").
                         Defaults to localhost:8080.
        """
        print("[1/3] Loading sentence-transformer model …")
        # SentenceTransformer converts text → dense float vectors
        self.model = SentenceTransformer(MODEL_NAME)

        print("[2/3] Connecting to Endee …")
        self.client = Endee(endee_token)
        if endee_url:
            self.client.set_base_url(endee_url)

        print("[3/3] Setting up index …")
        self._setup_index()
        print("✅  Search engine ready!\n")

    # ──────────────────────────────────────────────────────────────────────────
    # Private helpers
    # ──────────────────────────────────────────────────────────────────────────

    def _setup_index(self):
        """Create the Endee index if it does not already exist."""
        existing = [idx.name for idx in self.client.list_indexes()]
        if INDEX_NAME not in existing:
            self.client.create_index(
                name=INDEX_NAME,
                dimension=DIMENSION,
                space_type=SPACE_TYPE,
                precision=Precision.INT8   # INT8 saves memory with minimal accuracy loss
            )
            print(f"   Created new index: '{INDEX_NAME}'")
        else:
            print(f"   Using existing index: '{INDEX_NAME}'")

        self.index = self.client.get_index(name=INDEX_NAME)

    def _encode(self, texts: List[str]) -> List[List[float]]:
        """
        Convert a list of strings into a list of embedding vectors.

        Args:
            texts: Raw text strings to encode.

        Returns:
            A list of float lists, one per input string.
        """
        vectors = self.model.encode(texts, show_progress_bar=False)
        return vectors.tolist()

    # ──────────────────────────────────────────────────────────────────────────
    # Public API
    # ──────────────────────────────────────────────────────────────────────────

    def index_articles(self, articles: List[Dict[str, Any]], batch_size: int = 64):
        """
        Encode and store news articles in Endee.

        Each article dict must have:
            - id       (str)  : unique identifier
            - title    (str)  : article headline
            - content  (str)  : article body text
            - category (str)  : topic label (optional but useful)
            - source   (str)  : publisher name (optional)
            - url      (str)  : link to original article (optional)

        Args:
            articles:   List of article dicts.
            batch_size: Number of articles to upsert per API call.
        """
        print(f"Indexing {len(articles)} articles …")

        for i in range(0, len(articles), batch_size):
            batch = articles[i : i + batch_size]

            # Build the text we want to embed:
            # Combining title + content gives richer semantic signal
            texts = [
                f"{art['title']}. {art.get('content', '')}"
                for art in batch
            ]
            vectors = self._encode(texts)

            # Build the list of records for Endee
            records = [
                {
                    "id":     art["id"],
                    "vector": vec,
                    "meta": {
                        "title":    art["title"],
                        "content":  art.get("content", ""),
                        "category": art.get("category", "general"),
                        "source":   art.get("source", "unknown"),
                        "url":      art.get("url", ""),
                    }
                }
                for art, vec in zip(batch, vectors)
            ]

            self.index.upsert(records)
            print(f"   Upserted batch {i // batch_size + 1} ({len(batch)} articles)")

        print(f"✅  Done indexing {len(articles)} articles.\n")

    def search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Find the most semantically similar articles for a natural language query.

        Args:
            query:  Free-text question or keyword string.
            top_k:  Number of results to return.

        Returns:
            List of result dicts, each with keys:
                id, title, content, category, source, url, similarity_score
        """
        # Encode the query the same way we encoded articles
        query_vector = self._encode([query])[0]

        raw_results = self.index.query(vector=query_vector, top_k=top_k)

        results = []
        for hit in raw_results:
            meta = hit.meta or {}
            results.append({
                "id":               hit.id,
                "title":            meta.get("title", ""),
                "content":          meta.get("content", ""),
                "category":         meta.get("category", ""),
                "source":           meta.get("source", ""),
                "url":              meta.get("url", ""),
                "similarity_score": round(hit.similarity, 4),
            })

        return results

    def get_stats(self) -> Dict[str, Any]:
        """Return basic statistics about the index."""
        info = self.index.info()
        return {
            "index_name":    INDEX_NAME,
            "total_vectors": info.vectors_count,
            "dimension":     DIMENSION,
            "space_type":    SPACE_TYPE,
            "model":         MODEL_NAME,
        }
