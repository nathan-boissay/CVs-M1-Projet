from sqlalchemy import Boolean, Column, Integer, String, Float, Text
from .database import Base

class CV(Base):
    __tablename__ = "cvs"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    extracted_text = Column(Text, nullable=False)
    
    # Résultats IA
    score = Column(Float, nullable=True) # Ex: 85.5
    summary = Column(Text, nullable=True) # Explication du score
    skills_found = Column(String, nullable=True) # Liste de compétences en chaîne
    
    # Apprentissage utilisateur
    # 1 pour pertinent (pouce en l'air), -1 pour non pertinent (pouce vers le bas), 0 pour en attente
    feedback = Column(Integer, default=0) 
