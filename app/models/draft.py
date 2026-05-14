from pydantic import BaseModel
from typing import List, Dict, Any

class DraftRequest(BaseModel):
    query: str
    custom_rules: str = "None"

class DraftResponse(BaseModel):
    query: str
    draft: str
    sources_used: List[Dict[str, Any]]
