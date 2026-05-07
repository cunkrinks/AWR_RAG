# utils/filtering.py
# AWR‑RAG v2 — Filtering Utilities

def drop_empty_rows(df, cols):
    """
    Menghapus baris yang kosong di kolom tertentu.
    """
    return df.dropna(subset=cols, how="all")