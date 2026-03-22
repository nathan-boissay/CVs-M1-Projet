# Planning du Projet : Système de Tri de CVs avec Apprentissage (IA-Gateway)

Ce document décrit la répartition du travail de développement du système de tri de CVs basé sur l'IA **Google Gemini**, réparti sur les 3 sessions de travail.

## Session 1 : Fondations et Traitement des Données
**Objectifs de la session :**
* Définition de l'architecture du projet et du stack technique (FastAPI, SQLite, UI Web Vanilla).
* Mise en place de l'environnement de développement Python.
* Développement des endpoints Backend pour l'upload de fichiers PDF.
* Implémentation de l'extraction de texte brut à partir des CVs (PDF) via `pdfplumber`.
* Conception de la base de données SQLite pour stocker les profils extraits et les descriptions de poste.

## Session 2 : Moteur d'Intelligence Artificielle (Google Gemini)
**Objectifs de la session :**
* Intégration de l'API Google via le SDK `google-generativeai`.
* Utilisation du nouveau modèle ultra-rapide `gemini-2.5-flash`.
* Création du système dynamique de formulation de prompts (Zero-Shot) en intégrant la description de poste variable et le texte du CV.
* Structuration de la réponse JSON de Gemini pour obtenir : un Score de pertinence, une Liste de mots-clés, et une justification.
* Sauvegarde des scores et analyses générées dans la base de données backend.

## Session 3 : Interface Web Premium et Apprentissage (Learning)
**Objectifs de la session :**
* Développement du Frontend Web complet en HTML/CSS/JS (avec mode sombre et animations).
* Connexion du frontend aux APIs : formulaire pour la description de poste, Drag & Drop pour les CVs, et affichage dynamique de la grille des résultats triés par pertinence.
* **Composante d'Apprentissage (Feedback)** : Implémentation des boutons pour valider / rejeter un CV analysé.
* Mise à jour du backend pour utiliser la validation de l'utilisateur comme exemples pour les requêtes Gemini futures (*Few-Shot Prompting*) afin que l'IA s'adapte aux critères subjectifs du recruteur.
* Tests finaux et déploiement local.
