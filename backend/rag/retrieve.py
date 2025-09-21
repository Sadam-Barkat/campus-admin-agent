# backend/rag/retrieve.py

from __future__ import annotations

from typing import List, Dict

from .index import query_index


def retrieve_smit_context(query: str, persist_dir: str, top_k: int = 5) -> List[Dict]:
    """
    Convenience wrapper to query the SMIT knowledge base index.
    Returns list of {text, metadata, score}.
    """
    return query_index(query=query, persist_dir=persist_dir, top_k=top_k)
