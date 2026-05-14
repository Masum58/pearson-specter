"""
EASY ENGLISH EXPLANATION:
1. What this file does: This is part of the "Machine Learning Loop". When a human edits a draft, this file learns what the human changed.
2. Connects to: Used exclusively by api/routes/edits.py.
3. Why functions are used: analyze_edit() asks ChatGPT to compare the Original Draft vs the Edited Draft to figure out the user's hidden preference.
4. Output: A "Preference Rule" string which automatically modifies future prompts.
5. Data Flow: Two drafts come in -> One Rule leaves.
"""
from typing import Dict, Any
from openai import OpenAI
from app.core.config import settings

class EditAnalyzer:
    """Classify what the operator changed between original draft and new draft."""
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        
    def analyze_edit(self, original_draft: str, edited_draft: str) -> str:
        """
        Uses an LLM to compare the two versions and extract a reusable drafting rule.
        Example: "User prefers bullet points over paragraphs" or "User removed formal greetings."
        """
        if not settings.OPENAI_API_KEY or settings.OPENAI_API_KEY.startswith("sk-your"):
            # Synthetic output for local testing
            return "Mock Rule: Keep sentences shorter and use active voice."
            
        prompt = f"""Compare the ORIGINAL DRAFT and the EDITED FINAL DRAFT below.
Identify the stylistic or structural preference the editor applied.
Return a SINGLE short sentence instructing the AI on this preference for future drafts.

ORIGINAL DRAFT:
{original_draft}

EDITED FINAL DRAFT:
{edited_draft}

PREFERENCE RULE:"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error calling OpenAI API for Edit Analysis: {e}")
            return "Unknown preference."

analyzer = EditAnalyzer()
