"""
EASY ENGLISH EXPLANATION:
1. What this file does: It talks to OpenAI APIs to convert English text into mathematical Vectors (called Embeddings) like [0.1, 0.5, -0.2].
2. Connects to: Used heavily by retriever.py.
3. Why functions are used: embed_texts() is used because Qdrant Database only understands math (Vectors), not English.
4. Output: An array of Float Numbers (Vectors).
5. Data Flow: Clean text chunk comes in -> Math Vectors leave.
"""
from typing import List
from openai import OpenAI
from app.core.config import settings

class Embedder:
    """Takes chunks of text and uses the embedding API to convert them to Vectors."""
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = "text-embedding-3-small"

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """Calls OpenAI to generate embeddings. Handles API key absence gracefully for testing."""
        if not settings.OPENAI_API_KEY or settings.OPENAI_API_KEY.startswith("sk-your"):
            # Fallback mock for local testing without real keys
            print("Using mock generic embeddings. Please provide a real OpenAI key.")
            return [[0.0] * 1536 for _ in texts]
            
        try:
            response = self.client.embeddings.create(input=texts, model=self.model)
            return [data.embedding for data in response.data]
        except Exception as e:
            print(f"Error calling OpenAI API: {e}")
            return [[0.1] * 1536 for _ in texts]

embedder = Embedder()
