from pydantic import BaseModel
from typing import Optional, List

# Schéma pour l'analyse
class AnalyzeRequest(BaseModel):
    job_description: str

# Schémas de retour (Responses)
class CVBase(BaseModel):
    filename: str
    score: Optional[float] = None
    summary: Optional[str] = None
    skills_found: Optional[str] = None
    feedback: int = 0

class CVResponse(CVBase):
    id: int
    
    class Config:
        from_attributes = True

# Schéma pour le feedback utilisateur
class FeedbackRequest(BaseModel):
    cv_id: int
    feedback_value: int # 1 ou -1
