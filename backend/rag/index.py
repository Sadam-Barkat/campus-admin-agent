# backend/rag/index.py

from __future__ import annotations

import os
from pathlib import Path
from typing import List, Dict, Tuple

import chromadb
from chromadb.utils import embedding_functions

from .chunking import split_text
from config import settings
from utils.logger import logger


COLLECTION_NAME = "smit_kb"


def _get_client(persist_dir: str) -> chromadb.PersistentClient:
    Path(persist_dir).mkdir(parents=True, exist_ok=True)
    logger.info(f"[RAG] Using Chroma persist dir: {persist_dir}")
    return chromadb.PersistentClient(path=persist_dir)


def _get_collection(client: chromadb.PersistentClient,
                    model_name: str | None = None):
    """
    Prefer OpenAI embeddings if OPENAI_API_KEY is available. Falls back to
    SentenceTransformer locally otherwise.
    """
    openai_key = settings.OPENAI_API_KEY
    embed_model = model_name or getattr(settings, "EMBEDDING_MODEL", None) or "text-embedding-3-small"
    if openai_key:
        logger.info(f"[RAG] Embeddings backend: OpenAI ({embed_model})")
        ef = embedding_functions.OpenAIEmbeddingFunction(
            api_key=openai_key,
            model_name=embed_model,
        )
    else:
        # Local embedding model fallback
        local_model = model_name or "sentence-transformers/all-MiniLM-L6-v2"
        logger.info(f"[RAG] Embeddings backend: SentenceTransformer ({local_model})")
        ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name=local_model)
    return client.get_or_create_collection(name=COLLECTION_NAME,
                                           embedding_function=ef)


def build_index_from_text(text: str,
                          persist_dir: str,
                          source: str = "inline",
                          chunk_size: int = 800,
                          chunk_overlap: int = 150) -> Tuple[int, int]:
    """
    Build/update the Chroma index from provided text. Returns (#chunks, #added)
    """
    client = _get_client(persist_dir)
    col = _get_collection(client)

    chunks = split_text(text, chunk_size=chunk_size, chunk_overlap=chunk_overlap)

    ids = [f"{source}:{c['id']}" for c in chunks]
    documents = [c["text"] for c in chunks]
    metadatas = [{"source": source, "chunk_id": c["id"]} for c in chunks]

    # Upsert by deleting existing ids then adding
    try:
        col.delete(ids=ids)
    except Exception:
        pass

    if documents:
        col.add(ids=ids, documents=documents, metadatas=metadatas)
        logger.info(f"[RAG] Indexed {len(documents)} chunks from source={source}")
    return (len(chunks), len(documents))


def build_index_from_file(file_path: str, persist_dir: str,
                          chunk_size: int = 800, chunk_overlap: int = 150) -> Tuple[int, int]:
    """
    Build the index from a plaintext file containing SMIT knowledge.
    """
    path = Path(file_path)
    text = path.read_text(encoding="utf-8")
    return build_index_from_text(text, persist_dir=persist_dir, source=path.name,
                                 chunk_size=chunk_size, chunk_overlap=chunk_overlap)


def query_index(query: str, persist_dir: str, top_k: int = 5) -> List[Dict]:
    client = _get_client(persist_dir)
    col = _get_collection(client)
    logger.info(f"[RAG] Querying index: '{query}' (top_k={top_k})")
    res = col.query(query_texts=[query], n_results=top_k)
    # Chroma returns dict of lists
    docs = res.get("documents", [[]])[0]
    metadatas = res.get("metadatas", [[]])[0]
    distances = res.get("distances", [[]])[0] if "distances" in res else [None] * len(docs)
    out: List[Dict] = []
    for i, doc in enumerate(docs):
        meta = metadatas[i] if i < len(metadatas) else {}
        dist = distances[i] if i < len(distances) else None
        out.append({
            "text": doc,
            "metadata": meta,
            "score": None if dist is None else float(dist)
        })
    logger.info(f"[RAG] Retrieved {len(out)} matches")
    return out
