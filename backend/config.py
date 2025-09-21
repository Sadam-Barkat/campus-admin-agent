# backend/config.py

import os
from dotenv import load_dotenv

# Load .env file from the backend directory explicitly so it works no matter the CWD
ENV_PATH = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(ENV_PATH)

class Settings:
    # Database
    DATABASE_URL = os.getenv("DATABASE_URL")
    DATABASE_URL_ASYNC = os.getenv("DATABASE_URL_ASYNC")  # if provided, must be a valid asyncpg DSN

    # JWT
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES", 60))

    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    # Email (SMTP)
    SMTP_SERVER = os.getenv("SMTP_SERVER")
    SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
    SMTP_USER = os.getenv("SMTP_USER")
    SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")

    # RAG / Knowledge Base
    # Path to the SMIT knowledge base source file (plaintext or markdown)
    SMIT_KB_PATH = os.getenv("SMIT_KB_PATH")
    # Directory where the Chroma vector index will persist
    CHROMA_DIR = os.getenv("CHROMA_DIR", os.path.join(os.path.dirname(__file__), "data", "chroma"))
    # Embedding model name (OpenAI). If OPENAI_API_KEY is set, this will be used.
    # Common choices: text-embedding-3-small (fast/cheap), text-embedding-3-large (higher quality)
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")

    # CORS / Frontend origins (comma-separated list)
    _origins = os.getenv(
        "FRONTEND_ORIGINS",
        "http://localhost:3000,http://127.0.0.1:3000",
    )
    FRONTEND_ORIGINS = [o.strip() for o in _origins.split(",") if o.strip()]


# Single settings object
settings = Settings()
