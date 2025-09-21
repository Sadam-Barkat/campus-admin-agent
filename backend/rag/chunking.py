# backend/rag/chunking.py

from __future__ import annotations

from typing import Iterable, List, Dict


def split_text(
    text: str,
    chunk_size: int = 800,
    chunk_overlap: int = 150,
) -> List[Dict[str, str]]:
    """
    Simple whitespace-based chunking with overlap. Returns list of dicts with
    {"id": str, "text": str}.
    """
    words = text.split()
    chunks: List[Dict[str, str]] = []
    start = 0
    chunk_id = 0

    # Convert approx token-len by words for simplicity
    while start < len(words):
        end = min(len(words), start + chunk_size)
        chunk_words = words[start:end]
        if not chunk_words:
            break
        chunks.append({"id": f"chunk-{chunk_id}", "text": " ".join(chunk_words)})
        chunk_id += 1
        # overlap
        start = end - chunk_overlap
        if start < 0:
            start = 0
    return chunks
