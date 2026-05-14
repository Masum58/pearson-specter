from pydantic import BaseModel

class EditSubmission(BaseModel):
    query: str
    original_draft: str
    edited_draft: str

class EditResponse(BaseModel):
    message: str
    learned_rule: str
    total_active_rules: str
