"""
main.py — Entry point for the News Semantic Search Engine
===========================================================
Run this file to:
  1. Start up the search engine (connects to Endee)
  2. Index the sample news articles
  3. Run a set of demo queries showing semantic search in action
  4. Drop into an interactive REPL so you can try your own queries

Usage:
    python main.py

Prerequisites:
    1. Endee running on localhost:8080  (see README for Docker command)
    2. Python dependencies installed    (pip install -r requirements.txt)
"""

import sys
import os

# Add project root to path so imports work regardless of working directory
sys.path.insert(0, os.path.dirname(__file__))

from src.search_engine import NewsSearchEngine
from data.sample_articles import SAMPLE_ARTICLES


# ──────────────────────────────────────────────────────────────────────────────
# Configuration — edit these if your Endee setup is different
# ──────────────────────────────────────────────────────────────────────────────

ENDEE_TOKEN = ""          # Leave empty if you started Endee without NDD_AUTH_TOKEN
ENDEE_URL   = None        # None → defaults to http://localhost:8080/api/v1


# ──────────────────────────────────────────────────────────────────────────────
# Demo queries that showcase semantic (meaning-based) search
# ──────────────────────────────────────────────────────────────────────────────

DEMO_QUERIES = [
    "latest developments in artificial intelligence and machine learning",
    "renewable energy and solar power",
    "cancer treatment and medical breakthroughs",
    "cryptocurrency and stock market trends",
    "football Champions League results",
    "climate change and global warming",
    "gene editing therapy",
    "interest rate decision by central bank",
]


# ──────────────────────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────────────────────

def print_results(query: str, results: list):
    """Pretty-print search results to the terminal."""
    print(f"\n{'═' * 60}")
    print(f"  🔍  Query: \"{query}\"")
    print(f"{'═' * 60}")
    if not results:
        print("  No results found.")
        return
    for rank, r in enumerate(results, start=1):
        print(f"\n  #{rank}  [{r['category'].upper()}]  Score: {r['similarity_score']:.4f}")
        print(f"       📰  {r['title']}")
        print(f"       📡  Source: {r['source']}")
        # Trim long content for display
        snippet = r["content"][:120] + "…" if len(r["content"]) > 120 else r["content"]
        print(f"       📝  {snippet}")
        if r["url"]:
            print(f"       🔗  {r['url']}")


def run_demo(engine: NewsSearchEngine):
    """Run a fixed set of demo queries and print results."""
    print("\n" + "=" * 60)
    print("  DEMO MODE — Running pre-defined queries")
    print("=" * 60)
    for query in DEMO_QUERIES:
        results = engine.search(query, top_k=3)
        print_results(query, results)


def run_interactive(engine: NewsSearchEngine):
    """Start an interactive search REPL."""
    print("\n" + "=" * 60)
    print("  INTERACTIVE MODE")
    print("  Type a search query and press Enter.")
    print("  Type 'quit' or press Ctrl+C to exit.")
    print("=" * 60)
    while True:
        try:
            query = input("\n🔍  Your query: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye! 👋")
            break
        if not query:
            continue
        if query.lower() in {"quit", "exit", "q"}:
            print("Goodbye! 👋")
            break
        results = engine.search(query, top_k=5)
        print_results(query, results)


# ──────────────────────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────────────────────

def main():
    print("\n" + "=" * 60)
    print("  📰  News Semantic Search Engine")
    print("      Powered by Endee Vector Database")
    print("=" * 60 + "\n")

    # 1. Initialise the engine (connects to Endee, loads model)
    engine = NewsSearchEngine(endee_token=ENDEE_TOKEN, endee_url=ENDEE_URL)

    # 2. Index sample articles
    engine.index_articles(SAMPLE_ARTICLES)

    # 3. Print index stats
    stats = engine.get_stats()
    print("\n📊  Index Statistics:")
    for k, v in stats.items():
        print(f"     {k}: {v}")

    # 4. Run demo queries
    run_demo(engine)

    # 5. Interactive REPL
    run_interactive(engine)


if __name__ == "__main__":
    main()
