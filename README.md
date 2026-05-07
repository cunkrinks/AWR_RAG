# AWR‑RAG v2  
Oracle AWR Miner — Retrieval Augmented Generation Toolkit

AWR‑RAG v2 adalah toolkit modern untuk menganalisis performa Oracle Database
menggunakan pendekatan Retrieval‑Augmented Generation (RAG).  
Toolkit ini membaca output AWR Miner, membangun super‑documents, menyimpannya
ke Redis VectorStore, dan menghasilkan laporan performa yang komprehensif
menggunakan LLM.

---

## ✨ Fitur Utama

- Parsing otomatis AWR Miner
- Filtering SNAP_ID A1‑Relaxed‑TW (MAIN‑METRICS, MEMORY, AAS, TOP WAIT wajib)
- TOP SQL opsional
- Snapshot Superdocs (per SNAP_ID)
- Hourly Superdocs (agregasi per jam)
- OS Info Document
- Embedding LM Studio (OpenAI‑compatible)
- Redis VectorStore
- RAG Range Report (LLM)
- Animasi CLI modern (spinner + centang hijau)
- Struktur project profesional, siap open‑source

---

## 📦 Instalasi

Pastikan Python 3.10+.

```
pip install -r requirements.txt
```

Pastikan Redis berjalan:

```
redis-server
```

Pastikan LM Studio berjalan dengan:

- Model embedding (misal: BGE-M3)
- Model LLM (misal: deepseek-r1-distill-qwen-7b)
- OpenAI‑compatible server aktif

---

## 🚀 Cara Pakai

### 1. Mode Full RAG

```
python awrextractor_v2.py awr_miner.out
```

Output akan tersimpan di:

```
out_reports/awr_rag_report_<timestamp>.txt
```

### 2. Mode Build Docs Only

```
python awrextractor_v2.py awr_miner.out --docs-only
```

Output:

```
out_docs/all_superdocs.txt
```

---

## 📂 Struktur Output

- Snapshot Superdocs  
- Hourly Superdocs  
- OS Info Document  
- RAG Range Report  

---

## 🧠 Arsitektur

```
AWR Miner → Parser → DataFrame → Superdocs → Embedding → Redis → RAG → Report
```

---

## 🛠 Model Rekomendasi

- Embedding: BGE-M3 (LM Studio)
- LLM: deepseek-r1-distill-qwen-7b (LM Studio)

---

## 🧪 Testing

```
pytest tests/
```

---

## 🤝 Kontribusi

Pull request sangat diterima.  
Pastikan kode bersih, modular, dan mengikuti gaya v2.

---

## 📜 Lisensi

MIT License (lihat file LICENSE)