# utils/embeddings.py
# AWR‑RAG v2 — Embedding Utilities

from awr_rag_v2 import LMStudioEmbedding

def get_default_embedding():
    """
    Mengembalikan embedding default (LM Studio).
    """
    return LMStudioEmbedding()