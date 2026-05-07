# utils/parsing.py
# AWR‑RAG v2 — Parsing Utilities

def safe_split(line: str):
    """
    Split baris tabel dengan aman.
    Menghindari error jika kolom tidak rata.
    """
    if not line or not line.strip():
        return []
    return line.strip().split()