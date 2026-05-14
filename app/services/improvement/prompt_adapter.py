"""
EASY ENGLISH EXPLANATION:
1. What this file does: This remembers the rules learned by edit_analyzer.py and saves them for the future.
2. Connects to: Used by edits.py (to save) and generator.py (to retrieve).
3. Why functions are used: 
   - add_learned_rule(): Used to permanently save a new user preference.
   - get_active_rules(): Retrieves rules to inject into new AI drafts.
4. Output: A formatted string of previously learned rules.
5. Data Flow: Rules come from analyzer, saved here, and sent back out to the generator.
"""
from typing import List

class PromptAdapter:
    """
    Simulates storing preferences. 
    In a full production database, these would be saved in a UserPreferences table. 
    """
    def __init__(self):
        self.global_rules: List[str] = []

    def add_learned_rule(self, rule: str):
        if rule and rule not in self.global_rules and "Unknown" not in rule:
            self.global_rules.append(rule)

    def get_active_rules(self) -> str:
        """Returns the accumulated rules to be injected into the next prompt."""
        if not self.global_rules:
            return "None"
        # Return max 3 recent rules to bounded-context scaling
        return "\n".join([f"- {rule}" for rule in self.global_rules[-3:]]) 

adapter = PromptAdapter()
