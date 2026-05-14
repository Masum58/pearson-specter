# Developer Code Guide

This document clearly maps out the entire architecture and data flow. For every core file, it explicitly answers the following in simple English:
1. What the file does
2. Which files it connects to
3. Why the core functions were used
4. What the exact output is
5. Where the data comes from and where it goes

---

## 1. app/main.py
- **What it does**: This is the heart of the project. It starts the entire FastAPI web server.
- **Connects to**: `documents.py`, `health.py`, `drafts.py`, and `edits.py` inside the `routes` folder.
- **Why functions are used**: `app.include_router()` is used to attach all your different APIs to the main server so they are publicly accessible on the web.
- **Output**: The running Web Server and the Swagger `/docs` dashboard.
- **Data Flow**: Data comes directly from the User (Browser or Postman), enters here first, and automatically routes downward to the specific API files below.

## 2. app/api/routes/documents.py
- **What it does**: It creates the URL link `POST /documents/upload` where users upload their messy documents.
- **Connects to**: It connects downward to `extractor.py`, `chunker.py`, and `retriever.py`.
- **Why functions are used**: `upload_document()` is used to catch the physical file that the user uploaded from their computer. 
- **Output**: Returns a JSON success message like "Successfully processed document".
- **Data Flow**: File bytes come from the User -> goes to Extractor (becomes text) -> goes to Chunker (becomes paragraphs) -> goes to Retriever (saved as Vectors in Qdrant).

## 3. app/services/ocr/extractor.py
- **What it does**: It performs the OCR (Optical Character Recognition).
- **Connects to**: Receives data exclusively from `documents.py`.
- **Why functions are used**: `extract_text()` converts raw image/pdf bytes into readable text strings. 
- **Output**: A raw, messy string format of the document.
- **Data Flow**: Raw Python bytes enter -> Messy Text strings leave.

## 4. app/services/chunker/chunker.py
- **What it does**: It breaks the massive extracted text into smaller paragraphs ("chunks").
- **Connects to**: Receives data exclusively from `documents.py`.
- **Why functions are used**: `chunk_text()` is used because AI Vector Databases cannot properly "read" massive 100-page strings at once. They legally require small paragraphs to work efficiently.
- **Output**: A Python List of cleanly separated paragraphs.
- **Data Flow**: Messy Text string comes in -> Clean List of small chunks leaves.

## 5. app/services/embeddings/embedder.py
- **What it does**: It asks OpenAI APIs to securely convert English text into mathematical Vectors (called Embeddings) like `[0.1, 0.5, -0.2]`.
- **Connects to**: Used heavily by `retriever.py`.
- **Why functions are used**: `embed_texts()` is used because Qdrant Database only understands pure math (Vectors), not English. 
- **Output**: An array of Float Numbers (Vectors).
- **Data Flow**: Clean English chunks come in -> Math Vectors leave.

## 6. app/services/retrieval/retriever.py
- **What it does**: It connects directly to the Qdrant Vector Database. It saves chunks, and actively "searches" for chunks when a User asks a question! (This is known as Grounded RAG).
- **Connects to**: `embedder.py`, and `generator.py`.
- **Why functions are used**: 
  - `insert_chunks()`: Used to save new documents into the DB permanently.
  - `search()`: Used to find the top 3 paragraphs that match a user's question.
- **Output**: A List of the best-matching paragraph texts to be used as Evidence for ChatGPT.
- **Data Flow**: Text query comes from user -> turns into Vector -> searches Qdrant DB -> Returns Evidence Chunks.

## 7. app/services/generation/generator.py
- **What it does**: Uses the Evidence Chunks to carefully write a formal Legal Draft WITH strict citations so the AI doesn't hallucinate.
- **Connects to**: `retriever.py` (to get evidence) and `prompts.py` (to get strict instructions).
- **Why functions are used**: `generate_draft()` packages the Evidence and User Query together, safely sends it to ChatGPT (`gpt-4o`), and restricts it to writing the final memo.
- **Output**: A perfectly drafted Legal Memo string with `[Chunk-Index]` citations.
- **Data Flow**: Evidence chunks + User Query come in -> Sends to OpenAI -> Finished drafted Memo leaves to the user.

## 8. app/services/improvement/edit_analyzer.py & prompt_adapter.py
- **What it does**: This is the "Machine Learning Loop". When a human edits a draft, these files passively learn what the human changed so we never make the mistake twice.
- **Connects to**: Used exclusively by `api/routes/edits.py`.
- **Why functions are used**: `analyze_edit()` asks ChatGPT to intelligently compare the Original Draft vs the Edited Draft to figure out the user's hidden preference (like "User prefers bullet points").
- **Output**: A "Preference Rule" string which automatically modifies future prompts.
- **Data Flow**: Two drafts come in -> One Rule leaves -> Rule is permanently saved into memory for future drafts.

## 9. app/models/*.py (The Schema Files)
- **What it does**: These files (like `document.py`, `draft.py`) act strictly as "Gatekeepers" or "Bouncers" to protect the API routing system.
- **Why functions are used**: We construct them using Pydantic `BaseModel` to guarantee that API requests have the exact data types we need (e.g. making sure a user sends a String text, not a Number). If the user sends the wrong format from the web, FastAPI will automatically reject it safely before it breaks our main system!
- **Output**: Validation error rejections or safely passed clean data.
- **Data Flow**: Web JSON payload enters -> Validated strict Python Object leaves.
