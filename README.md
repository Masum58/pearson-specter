# Pearson Specter AI - Document Intelligence

This repository contains the take-home assessment for the AI Engineer role at Pearson Specter Litt.

## Overview
A production-grade Legal drafting assistant providing:
1. **Document Processing**: Ingesting messy scanned/noisy PDFs and chunking them.
2. **Grounded Retrieval**: RAG-based semantic vector search.
3. **Draft Generation**: Evidence-backed LLM drafting with strict `<Chunk-X>` source citations to prevent hallucinations.
4. **Continuous Learning**: Utilizing an explicit machine learning loop (Analyzer -> Adapter) to parse Operator Edits and update prompt rules automatically.

## Tech Stack
- **Framework**: `FastAPI` (Python) built using clean Domain-Driven Design concepts.
- **RAG & Search**: Local `Qdrant` (Vector store) and `text-embedding-3-small`.
- **Generation & OCR**: `gpt-4o` for extracting notes, evaluating Operator Edits, and drafting Memos.

## How to Set Up & Run
1. Install Docker, and spin up isolated instances of Qdrant and PostgreSQL:
   ```bash
   docker-compose up -d
   ```
2. Put your real OpenAI API Key inside the hidden `.env` file at the root.
3. Create a python virtual environment and start FastAPI:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```
4. Access the auto-generated Swagger UI Docs at `http://127.0.0.1:8000/docs`.

## Tradeoffs & Design Decisions 
(Answering constraints from Evaluation Rubric)

### 1. Document Processing (OCR)
Our service wraps a simulated call to OpenAI Vision rather than attempting local Tesseract OCR.
- **Tradeoff**: Tesseract is free but utterly fails on handwritten/messy low-quality scans. Cloud vision APIs handle complex layouts and noise effortlessly. We optimized for highest possible downstream accuracy.

### 2. Retrieval & Grounding
We pair chunk texts inside the localized Vector payload directly, removing the need for a convoluted Cross-Encoder in phase 1.
- **Tradeoff**: A bit more memory footprint per node, but latency is strictly minimized for fast retrieval.

### 3. Edits Loop vs RLHF
We did not use RLHF (Reinforcement Learning from Human Feedback) because it is slow, opaque, and over-engineered for a startup memo tool.
- **Tradeoff**: Instead, we built a lightweight `edit_analyzer.py` that utilizes an LLM to specifically classify *changes* between a system draft and a human draft, then builds explicit "Preference Rules" mapped strictly to the generation prompt. This scales, is interpretable to humans, and adapts instantly.

---
### Endpoints Flow
1. **POST** `/documents/upload` -> Cleanly extracts and chunks content.
2. **POST** `/drafts/generate` -> Generates memo specifically using vector chunks with evidence indices.
3. **POST** `/edits/submit` -> Operator uploads better draft; AI evaluates and learns automatically.
