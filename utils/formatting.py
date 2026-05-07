# utils/formatting.py
# AWR‑RAG v2 — Formatting Utilities

def pad(text, width=20):
    """
    Memformat teks agar rata kiri dengan padding.
    """
    return str(text).ljust(width)

def hr():
    """
    Horizontal rule standar.
    """
    return "=" * 60