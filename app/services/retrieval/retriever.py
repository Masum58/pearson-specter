"""
EASY ENGLISH EXPLANATION:
1. What this file does: It connects directly to the Qdrant Vector Database. It saves chunks, and actively "searches" for chunks when a User asks a question! (This is Grounded RAG).
2. Connects to: database.py, embedder.py, and generator.py.
3. Why functions are used: 
   - insert_chunks(): Used to save new documents into the DB permanently.
   - search(): Used to find the top 3 paragraphs that match a user's question.
4. Output: A List of the best-matching paragraph texts to be used as Evidence.
5. Data Flow: Text query comes from user -> turns into Vector -> searches Qdrant DB -> Returns Evidence Chunks.
"""
import uuid
from typing import List, Dict, Any
from qdrant_client.models import PointStruct
from app.core.database import vectordb
from app.services.embeddings.embedder import embedder
from app.core.config import settings

class Retriever:
    """Handles storing into semantic index and searching with queries."""

    def insert_chunks(self, chunks: List[Dict[str, Any]]):
        """
        Store embeddings into semantic index.
        Maps to Phase 4 workflow: chunks -> convert to vectors -> build index.
        """
        # Extract raw texts to embed
        texts = [c["text"] for c in chunks]
        
        # Get vectors
        vectors = embedder.embed_texts(texts)
        
        # Prepare points for Qdrant (Knowledge Base)
        points = []
        for i, chunk in enumerate(chunks):
            point_id = str(uuid.uuid4())
            points.append(
                PointStruct(
                    id=point_id,
                    vector=vectors[i],
                    # We store Doc chunks ALONG with embeddings in Qdrant's payload payload
                    payload={"text": chunk["text"], "metadata": chunk["metadata"]}
                )
            )
        
        try:
            vectordb.client.upsert(
                collection_name=settings.QDRANT_COLLECTION_NAME,
                points=points
            )
            print(f"Inserted {len(points)} chunks into Knowledge Base.")
        except Exception as e:
            print(f"Database upsert failed: {e}")

    def search(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        User Query -> Embedding API -> Semantic search over Knowledge Base.
        """
        query_vector = embedder.embed_texts([query])[0]
        
        try:
            hits = vectordb.client.search(
                collection_name=settings.QDRANT_COLLECTION_NAME,
                query_vector=query_vector,
                limit=top_k
            )
            # Return matching chunk payloads (context text + metadata)
            return [hit.payload for hit in hits]
        except Exception as e:
            print(f"Vector search failed: {e}")
            return [{"text": "Mock context since DB is down.", "metadata": {}}]

retriever = Retriever()
