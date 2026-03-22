import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

def analyze_cv(job_description: str, cv_text: str, past_examples: list) -> dict:
    """
    Analyse un CV par rapport à une offre d'emploi via Gemini.
    past_examples: Liste de dictionnaires contenant {"cv_text": "...", "feedback": 1 ou -1}
    Retourne un dict structuré {"score": 85, "summary": "...", "skills_found": "..."}
    """
    # Forcer le rechargement du fichier .env pour éviter que uvicorn garde un cache vide
    load_dotenv(override=True)
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    # Construction du système d'apprentissage (Few-Shot dynamically)
    learning_context = ""
    if past_examples:
        learning_context = "\n[CONTEXTE D'APPRENTISSAGE - PRÉFÉRENCES DU RECRUTEUR]\nVoici quelques exemples de CVs qui ont été évalués manuellement par le recruteur pour cette session:\n"
        for ex in past_examples:
            status = "TRÈS PERTINENT (Retenu)" if ex['feedback'] == 1 else "NON PERTINENT (Rejeté)"
            learning_context += f"- CV Exemple ({status}) : {ex['cv_text'][:500]}...\n"
        learning_context += "\nAdaptez votre jugement sur le CV actuel en tenant compte de ces préférences explicites.\n"
    
    prompt = f"""
Vous êtes un expert en recrutement IA (système d'ATS avancé).
Votre mission est d'évaluer la pertinence d'un CV par rapport à une description de poste.

[DESCRIPTION DU POSTE]
{job_description}

{learning_context}

[CV À ÉVALUER]
{cv_text}

Tâche: Analysez le CV et générez une évaluation au format strict JSON suivant (sans aucun formatage Markdown additionnel comme ```json):
{{
  "score": <entier entre 0 et 100 indiquant le pourcentage de correspondance globale>,
  "summary": "<chaîne courte expliquant pourquoi ce score a été donné (max 3 phrases)>",
  "skills_found": "<liste de mots-clés pertinents trouvés dans le CV, séparés par des virgules>"
}}
"""
    try:
        response = model.generate_content(prompt)
        text_response = response.text.replace('```json', '').replace('```', '').strip()
        data = json.loads(text_response)
        return {
            "score": float(data.get("score", 0)),
            "summary": data.get("summary", "Pas de résumé fourni"),
            "skills_found": str(data.get("skills_found", ""))
        }
    except Exception as e:
        with open("real_error.txt", "w", encoding="utf-8") as f:
            f.write(str(e))
        print(f"Erreur d'analyse IA : {e}")
        return {
            "score": 0.0,
            "summary": "Erreur lors de l'analyse avec l'IA.",
            "skills_found": ""
        }
