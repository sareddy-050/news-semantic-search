"""
tests/test_search_engine.py
============================
Unit tests for the NewsSearchEngine.

These tests use mocks so you DON'T need Endee running to execute them.
This makes them safe for CI/CD pipelines.

Run with:
    python -m pytest tests/ -v
"""

import unittest
from unittest.mock import MagicMock, patch, PropertyMock


# ──────────────────────────────────────────────────────────────────────────────
# We patch heavy dependencies (Endee client, SentenceTransformer) so tests
# run instantly without a database or GPU.
# ──────────────────────────────────────────────────────────────────────────────

class TestNewsSearchEngine(unittest.TestCase):

    def _make_engine(self):
        """Create a NewsSearchEngine with all external dependencies mocked."""
        with patch("src.search_engine.SentenceTransformer") as mock_st, \
             patch("src.search_engine.Endee") as mock_endee_cls:

            # Mock the embedding model
            mock_model = MagicMock()
            import numpy as np
            mock_model.encode.return_value = np.zeros((1, 384))
            mock_st.return_value = mock_model

            # Mock Endee client
            mock_client = MagicMock()
            mock_client.list_indexes.return_value = []  # No existing indexes
            mock_index = MagicMock()
            mock_client.get_index.return_value = mock_index
            mock_endee_cls.return_value = mock_client

            from src.search_engine import NewsSearchEngine
            engine = NewsSearchEngine()
            engine._mock_model  = mock_model
            engine._mock_client = mock_client
            engine._mock_index  = mock_index
            return engine

    # ──────────────────────────────────────────────────────────────────────────

    def test_engine_initialises(self):
        """The engine should initialise without raising exceptions."""
        engine = self._make_engine()
        self.assertIsNotNone(engine)

    def test_index_articles_calls_upsert(self):
        """index_articles should call upsert on the Endee index."""
        engine = self._make_engine()
        import numpy as np
        engine.model.encode.return_value = np.zeros((2, 384))

        articles = [
            {"id": "a1", "title": "Test Article 1", "content": "Content 1",
             "category": "tech", "source": "X", "url": "http://x.com/1"},
            {"id": "a2", "title": "Test Article 2", "content": "Content 2",
             "category": "sports", "source": "Y", "url": "http://y.com/2"},
        ]
        engine.index_articles(articles)
        engine.index.upsert.assert_called_once()

    def test_search_returns_list(self):
        """search() should always return a list."""
        engine = self._make_engine()
        import numpy as np
        engine.model.encode.return_value = np.zeros((1, 384))

        # Mock the query response
        mock_hit = MagicMock()
        mock_hit.id = "art_001"
        mock_hit.similarity = 0.92
        mock_hit.meta = {
            "title": "Some Article",
            "content": "Some content",
            "category": "tech",
            "source": "TechCrunch",
            "url": "http://tc.com",
        }
        engine.index.query.return_value = [mock_hit]

        results = engine.search("artificial intelligence", top_k=1)
        self.assertIsInstance(results, list)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Some Article")
        self.assertAlmostEqual(results[0]["similarity_score"], 0.92)

    def test_search_result_has_required_keys(self):
        """Each result dict must contain all expected keys."""
        engine = self._make_engine()
        import numpy as np
        engine.model.encode.return_value = np.zeros((1, 384))

        mock_hit = MagicMock()
        mock_hit.id = "x1"
        mock_hit.similarity = 0.8
        mock_hit.meta = {
            "title": "Title", "content": "Body",
            "category": "finance", "source": "FT", "url": "",
        }
        engine.index.query.return_value = [mock_hit]

        results = engine.search("stock market", top_k=1)
        expected_keys = {"id", "title", "content", "category",
                         "source", "url", "similarity_score"}
        self.assertEqual(set(results[0].keys()), expected_keys)

    def test_search_empty_results(self):
        """search() should handle an empty result set gracefully."""
        engine = self._make_engine()
        import numpy as np
        engine.model.encode.return_value = np.zeros((1, 384))
        engine.index.query.return_value = []

        results = engine.search("something obscure", top_k=5)
        self.assertEqual(results, [])

    def test_index_articles_batching(self):
        """index_articles should split large lists into batches."""
        engine = self._make_engine()
        import numpy as np

        articles = [
            {"id": f"a{i}", "title": f"Article {i}", "content": "x",
             "category": "misc", "source": "S", "url": ""}
            for i in range(130)
        ]
        # encode returns one vector per article in the batch
        def fake_encode(texts, **kwargs):
            return np.zeros((len(texts), 384))
        engine.model.encode.side_effect = fake_encode

        engine.index_articles(articles, batch_size=64)

        # 130 articles with batch_size=64 → 3 batches → 3 upsert calls
        self.assertEqual(engine.index.upsert.call_count, 3)


if __name__ == "__main__":
    unittest.main()
