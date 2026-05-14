"""
EASY ENGLISH EXPLANATION:
1. What this file does: It creates the POST /drafts/generate endpoint for the user.
2. Connects to: generator.py (which handles the AI drafting logic).
3. Why functions are used: generate_draft() is used to safely receive the user's prompt request from the web.
4. Output: Returning the finished formal Legal Draft format via JSON.
5. Data Flow: User query comes from Web -> sent to generator.py -> outputs Legal Draft.
"""
from fastapi import APIRouter
from app.services.generation.generator import generator
from app.models.draft import DraftRequest

router = APIRouter()

@router.post("/generate")
async def generate_draft(request: DraftRequest):
    """
    POST /drafts/generate
    Takes a drafting requirement (e.g. "Create case summary"), runs a semantic search,
    and uses the evidence to securely generate a legal draft.
    """
    result = generator.generate_draft(
        query=request.query, 
        active_learning_rules=request.custom_rules
    )
    return result
