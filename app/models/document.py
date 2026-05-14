from pydantic import BaseModel
from typing import Optional

class DocumentMetadata(BaseModel):
    """Schema for managing Document data without needing raw SQL."""
    document_id: str
    filename: str
    chunk_index: int
    source_type: str = "pdf"
    
class DocumentUploadResponse(BaseModel):
    message: str
    chunks_extracted: int
    preview_chunks: Optional[list] = None
