"""
EASY ENGLISH EXPLANATION:
1. What this file does: It creates the URL link POST /documents/upload where users upload their messy documents.
2. Connects to: It connects downward to extractor.py, chunker.py, and retriever.py.
3. Why functions are used: upload_document() is used to catch the physical file that the user uploaded.
4. Output: Returns a JSON success message like "Successfully processed document".
5. Data Flow: File bytes come from the User -> goes to Extractor (becomes text) -> goes to Chunker (becomes paragraphs) -> goes to Retriever (saved as Vectors in Qdrant).
"""
from fastapi import APIRouter, File, UploadFile
from app.services.ocr.extractor import extractor
from app.services.chunker.chunker import chunker
from app.services.retrieval.retriever import retriever

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """
    Endpoint to receive messy documents. 
    It reads the file, applies OCR, and chunks it.
    """
    content = await file.read()
    
    # 1. Extract Text (Simulated OCR)
    raw_text = extractor.extract_text(content)
    
    # 2. Chunk the text
    chunks = chunker.chunk_text(raw_text, file.filename)
    
    # 3. Store into Semantic Index (Embeddings + DB)
    retriever.insert_chunks(chunks)
    
    return {
        "message": f"Successfully processed and stored {file.filename}",
        "chunks_extracted": len(chunks)
    }
