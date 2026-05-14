"""
EASY ENGLISH EXPLANATION:
1. What this file does: Uses the Evidence Chunks to carefully write a formal Legal Draft WITH citations so the AI doesn't hallucinate.
2. Connects to: retriever.py (to get evidence) and prompts.py (to get instructions).
3. Why functions are used: generate_draft() packages the Evidence and User Query together, sends it to ChatGPT (gpt-4o), and asks it to write the final memo safely.
4. Output: A perfectly drafted Legal Memo string with [Chunk-Index] citations.
5. Data Flow: Evidence chunks + User Query come in -> Sends to OpenAI -> Finished Draft leaves to the user.
"""
from typing import Dict, Any
from openai import OpenAI
from app.core.config import settings
from app.services.retrieval.retriever import retriever
from app.services.generation.prompts import DRAFT_GENERATION_SYSTEM_PROMPT, DRAFT_GENERATION_USER_PROMPT

class DraftGenerator:
    """Takes chunks + Query -> Draft"""
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = "gpt-4o" # Strict models for quality

    def generate_draft(self, query: str, active_learning_rules: str = "None") -> Dict[str, Any]:
        """
        1. Retrieves relevant chunks via Vector Search.
        2. Formats them into the strict prompt.
        3. Calls LLM to generate grounded drafted output.
        """
        # Step 1: Grounded Retrieval
        chunks = retriever.search(query=query, top_k=3)
        
        # Step 2: Format Context with specific Chunk IDs for citations
        context_str = ""
        for chunk in chunks:
            index = chunk.get("metadata", {}).get("chunk_index", "Unknown")
            context_str += f"[Chunk-{index}]: {chunk['text']}\n\n"
            
        user_prompt = DRAFT_GENERATION_USER_PROMPT.format(
            context=context_str,
            query=query,
            custom_rules=active_learning_rules
        )
        
        if not settings.OPENAI_API_KEY or settings.OPENAI_API_KEY.startswith("sk-your"):
            print("Mocking generation because real API key is missing.")
            return {
                "query": query,
                "draft": f"Mock Draft: Based on the facts [Chunk-1], we establish confidence.",
                "sources_used": chunks
            }
            
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": DRAFT_GENERATION_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.2 # 0.2 temperature ensures highly grounded logic
            )
            draft_text = response.choices[0].message.content
            
            return {
                "query": query,
                "draft": draft_text,
                "sources_used": chunks
            }
        except Exception as e:
            print(f"Error calling OpenAI Chat API: {e}")
            return {
                "query": query,
                "draft": "Error generating draft due to API issue.",
                "sources_used": chunks
            }

generator = DraftGenerator()
