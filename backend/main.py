from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas
from .database import engine, get_db
from .services.pdf_service import extract_text_from_pdf
from .services.ai_service import analyze_cv

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="CV Sorting App (IA-Gateway)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Les routes API continuent ici...

@app.post("/api/upload", response_model=schemas.CVResponse)
async def upload_cv(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Seuls les fichiers PDF sont acceptés")
    
    contents = await file.read()
    extracted_text = extract_text_from_pdf(contents)
    
    if not extracted_text:
        raise HTTPException(status_code=400, detail="Impossible d'extraire le texte du PDF.")
        
    db_cv = models.CV(
        filename=file.filename,
        extracted_text=extracted_text,
        score=None,
        summary=None,
        skills_found=None,
        feedback=0
    )
    db.add(db_cv)
    db.commit()
    db.refresh(db_cv)
    
    return db_cv

@app.get("/api/cvs", response_model=List[schemas.CVResponse])
def get_cvs(db: Session = Depends(get_db)):
    cvs = db.query(models.CV).all()
    # Trier par score de façon décroissante (Les None à la fin)
    return sorted(cvs, key=lambda x: x.score if x.score is not None else -1, reverse=True)

@app.post("/api/feedback", response_model=schemas.CVResponse)
def set_feedback(req: schemas.FeedbackRequest, db: Session = Depends(get_db)):
    db_cv = db.query(models.CV).filter(models.CV.id == req.cv_id).first()
    if not db_cv:
        raise HTTPException(status_code=404, detail="CV non trouvé")
    
    # Mettre à jour le feedback
    db_cv.feedback = req.feedback_value
    db.commit()
    db.refresh(db_cv)
    return db_cv

@app.post("/api/analyze", response_model=List[schemas.CVResponse])
async def analyze_all_cvs(req: schemas.AnalyzeRequest, db: Session = Depends(get_db)):
    # Récupérer l'historique de feedback (apprentissage)
    feedbacks = db.query(models.CV).filter(models.CV.feedback != 0).all()
    past_examples = [
        {"cv_text": cv.extracted_text, "feedback": cv.feedback}
        for cv in feedbacks
    ]
    
    cvs = db.query(models.CV).all()
    analyzed_cvs = []
    
    for cv in cvs:
        # Relancer l'analyse que si besoin (ou forcer pour la démo)
        result = analyze_cv(req.job_description, cv.extracted_text, past_examples)
        cv.score = result["score"]
        cv.summary = result["summary"]
        cv.skills_found = result["skills_found"]
        
        db.commit()
        db.refresh(cv)
        analyzed_cvs.append(cv)
        
    return sorted(analyzed_cvs, key=lambda x: x.score if x.score is not None else -1, reverse=True)

# Important : On monte les fichiers statiques (le frontend) à la racine `/`
# Cela doit toujours se placer après les routes API pour ne pas les bloquer !
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
