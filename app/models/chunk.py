from pydantic import BaseModel
from app.models.document import DocumentMetadata

class ChunkData(BaseModel):
    """Schema for individual text chunks inside the Vector DB."""
    text: str
    metadata: DocumentMetadata
