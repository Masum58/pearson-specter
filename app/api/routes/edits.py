"""
EASY ENGLISH EXPLANATION:
1. What this file does: It creates the POST /edits/submit endpoint for the user to submit edits.
2. Connects to: edit_analyzer.py and prompt_adapter.py.
3. Why functions are used: submit_edit() is used to catch the user's manual fix and send it to the AI for learning.
4. Output: Returning a success message showing the newly learned Preference Rule.
5. Data Flow: Original & Edited drafts come from Web -> analyzed to find rule -> rule saved in memory.
"""
from fastapi import APIRouter
from app.services.improvement.edit_analyzer import analyzer
from app.services.improvement.prompt_adapter import adapter
from app.models.edit import EditSubmission

router = APIRouter()

@router.post("/submit")
async def submit_edit(submission: EditSubmission):
    """
    POST /edits/submit
    Accepts the original draft and the operator's corrected draft.
    Extracts the pattern, and updates the prompt adapter automatically.
    """
    # 1. Analyze the difference to learn the rule
    learned_rule = analyzer.analyze_edit(
        original_draft=submission.original_draft,
        edited_draft=submission.edited_draft
    )
    
    # 2. Store the rule bridging it back to Draft Generation
    adapter.add_learned_rule(learned_rule)
    
    return {
        "message": "Successfully learned from operator's edit.",
        "learned_rule": learned_rule,
        "total_active_rules": adapter.get_active_rules()
    }
