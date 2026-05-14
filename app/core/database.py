from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from app.core.config import settings

class VectorDatabase:
    """
    Handles the connection to our Semantic Index (Knowledge base).
    Stores: 1. Embeddings 2. Doc chunks
    """
    def __init__(self):
        # We try to connect to the Qdrant instance. 
        self.client = QdrantClient(url=settings.QDRANT_URL)
        self._init_collection()

    def _init_collection(self):
        try:
            # We assume text-embedding-3-small which has 1536 dimensions
            collections = self.client.get_collections().collections
            collection_names = [c.name for c in collections]
            
            if settings.QDRANT_COLLECTION_NAME not in collection_names:
                self.client.create_collection(
                    collection_name=settings.QDRANT_COLLECTION_NAME,
                    vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
                )
        except Exception as e:
            # Graceful warning for local reviewers who haven't started Docker yet
            print(f"Warning: Could not initialize Qdrant. Is the DB running? {e}")

vectordb = VectorDatabase()
