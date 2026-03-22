# IA-Gateway ATS : Système Intelligent de Tri de CVs

Une mini-application web complète permettant d'analyser, noter et trier automatiquement des candidatures (fichiers PDF) par rapport à une description de poste en utilisant l'intelligence artificielle (Google Gemini 2.5 Flash). L'outil intègre un système d'apprentissage (Few-Shot Prompting) permettant à l'IA d'ajuster son jugement selon les choix (Pertinent/Non-Pertinent) de l'utilisateur.

## ✨ Fonctionnalités Principales
- **Extraction Native** : Lecture et extraction du texte des CVs en PDF.
- **Analyse Dynamique** : Notation de la pertinence et explication des décisions basées sur votre propre description du poste.
- **Apprentissage Actif (Feedback)** : L'IA affine ses notations futures (intégration d'exemples dans le prompt) en fonction de vos clics sur "Pertinent 👍" ou "Rejeté 👎".
- **Interface UX Premium** : Application Single Page esthétique avec mode sombre et Glassmorphism.

## ⚙️ Prérequis
- Python 3.9 ou supérieur.
- Une clé API Google Gemini (Tier Gratuit possible via [Google AI Studio](https://aistudio.google.com/)).

## 🚀 Installation & Lancement Rapide

1. **Créer et activer l'environnement virtuel :**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate      # Sur Windows
   # source venv/bin/activate   # Sur Mac/Linux
   ```

2. **Installer les dépendances :**
   ```bash
   pip install fastapi "uvicorn[standard]" sqlalchemy pdfplumber python-multipart python-dotenv google-generativeai pydantic
   ```

3. **Configurer votre clé API IA :**
   Créez un simple fichier nommé `.env` à la racine du dossier du projet, et insérez-y votre clé de cette façon :
   ```env
   GEMINI_API_KEY=AIzaSy...votre_cle_ici
   ```

4. **Démarrer le serveur local :**
   ```bash
   uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
   ```

## 🖥 Utilisation
Une fois le serveur lancé, ouvrez directement votre navigateur Web et rendez-vous sur :  
👉 **http://127.0.0.1:8000**

Tout est centralisé ! Glissez-déposez vos fichiers PDF, tapez votre description de poste idéale, et cliquez sur "Lancer l'Analyse IA".

---


