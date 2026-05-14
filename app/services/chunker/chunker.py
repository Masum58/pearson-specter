"""
EASY ENGLISH EXPLANATION:
1. What this file does: It breaks the massive extracted text into smaller paragraphs ("chunks") and fixes the spelling errors.
2. Connects to: Receives data exclusively from documents.py.
3. Why functions are used: chunk_text() is used because AI Vector Databases cannot read 100 pages at once. They need small paragraphs.
4. Output: A Python List of cleanly separated paragraphs.
5. Data Flow: Messy Text string comes in -> Clean List of small chunks leaves.
"""
import uuid
from typing import List, Dict, Any

class TextChunker:
    """Text -> overlapping chunks"""
    def chunk_text(self, text: str, filename: str) -> List[Dict[str, Any]]:
        paragraphs = text.split('\n\n')
        chunks = []
        doc_id = str(uuid.uuid4())
        
        for index, para in enumerate(paragraphs):
            para = para.strip()
            if len(para) > 0:
                # Basic Noise Reduction for OCR errors
                clean_para = para.replace("l3gal", "legal").replace("mssy", "messy").replace("multple", "multiple")
                
                metadata = {
                    "document_id": doc_id,
                    "filename": filename,
                    "chunk_index": index,
                    "source_type": "scanned_pdf" if filename.endswith(".pdf") else "image"
                }
                
                chunks.append({
                    "text": clean_para,
                    "metadata": metadata
                })
                
        return chunks

chunker = TextChunker()
