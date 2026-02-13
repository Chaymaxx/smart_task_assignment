# Interview Trainer + Chatbot

## Description
Interview Trainer est une plateforme interactive pour la préparation aux entretiens techniques en Python.
Elle permet de :
* Parcourir des questions par thème et niveau de difficulté.
* Afficher les réponses, exemples de code et informations supplémentaires.
* Interagir avec un chatbot intelligent basé sur la similarité sémantique pour poser des questions librement.

---

## Fonctionnalités

### Module Questions
* Filtrage par :
    * Topic (ex: Python Basics, OOP, Data Structures)
    * Difficulty (Easy, Medium, Hard)
* Navigation :
    * Boutons Previous / Next
* Affichage :
    * Question et Réponse
    * Code example
    * Tags, complexité temporelle et spatiale

### Chatbot IA
* Chatbot basé sur SentenceTransformers.
* Recherche sémantique dans le dataset.
* Gestion des salutations (hello, hi, bonjour).
* Seuil de similarité pour éviter les réponses hors sujet.

---

## Structure du projet
```
smart_task_assignment/
├── data/
│   └── python_interview_questions_500.csv
├── app.py
├── requirements.txt
└── README.md
```
---

## Dataset
Le dataset contient les colonnes suivantes :
* id
* question
* answer
* difficulty
* topic
* subcategory
* difficulty_score
* tags
* code_example
* time_complexity
* space_complexity

---

## Installation

### 1. Cloner le projet
```bash
git clone [https://github.com/chaymaxx/interview-trainer.git](https://github.com/chaymaxx/interview-trainer.git)
cd interview-trainer
```
### 2. Créer un environnement virtuel
``` Bash
python -m venv venv
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate
```
### 3. Installer les dépendances
```Bash
pip install -r requirements.txt
```

#### Lancement de l'application:
```Bash
streamlit run app.py
``` 
Puis ouvrir l'adresse suivante dans le navigateur : http://localhost:8501

#### Fonctionnement du Chatbot

    Les questions et réponses du dataset sont encodées en vecteurs (embeddings).

    La question de l'utilisateur est transformée en vecteur.

    Une similarité cosinus est calculée entre les vecteurs.
    
    La réponse la plus proche sémantiquement est retournée.

#### Améliorations futures

    Génération automatique de QCM.

    Mode examen avec score et Timer d'entretien.

    Génération de nouvelles questions via LLM (OpenAI / Mistral / Llama).

    Authentification utilisateur et Dashboard de progression.


#### Ce projet est destiné à un usage éducatif et académique.

#### Remarque
Le chatbot n'est pas un modèle génératif mais un moteur de recherche sémantique basé sur le dataset fourni. Les réponses dépendent directement de la qualité des données indexées.
