# backend/scripts/build_smit_index.py
"""
Build or rebuild the SMIT knowledge base vector index using ChromaDB.

Usage examples:
  # Uses SMIT_KB_PATH and CHROMA_DIR from .env
  python -m backend.scripts.build_smit_index

  # Override the source file
  python -m backend.scripts.build_smit_index --file ./data/smit_kb.txt

  # Override the persist directory
  python -m backend.scripts.build_smit_index --persist ./data/chroma
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Ensure 'backend' is importable when running as a module
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_ROOT = os.path.dirname(CURRENT_DIR)
sys.path.append(os.path.dirname(BACKEND_ROOT))

from backend.config import settings  # type: ignore
from backend.rag.index import build_index_from_file  # type: ignore


def main():
    load_dotenv()  # pick up env variables for defaults

    parser = argparse.ArgumentParser(description="Build the SMIT knowledge base index")
    parser.add_argument(
        "--file",
        default=settings.SMIT_KB_PATH,
        help="Path to the SMIT knowledge base text/markdown file (default: SMIT_KB_PATH)",
    )
    parser.add_argument(
        "--persist",
        default=settings.CHROMA_DIR,
        help="Directory to persist the Chroma index (default: CHROMA_DIR)",
    )
    parser.add_argument("--chunk-size", type=int, default=800, help="Chunk size (words)")
    parser.add_argument("--chunk-overlap", type=int, default=150, help="Chunk overlap (words)")

    args = parser.parse_args()

    if not args.file:
        raise SystemExit("SMIT knowledge file path not provided. Set SMIT_KB_PATH or pass --file.")

    file_path = Path(args.file)
    if not file_path.exists():
        raise SystemExit(f"Knowledge file not found: {file_path}")

    chunks_total, added = build_index_from_file(
        file_path=str(file_path),
        persist_dir=args.persist,
        chunk_size=args.chunk_size,
        chunk_overlap=args.chunk_overlap,
    )

    print(
        f"Index built successfully. Chunks processed: {chunks_total}, added: {added}. Persist dir: {args.persist}"
    )


if __name__ == "__main__":
    main()
