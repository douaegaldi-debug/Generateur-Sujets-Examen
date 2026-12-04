import os
import json
import time
from dotenv import load_dotenv
from google import genai

# Charger les variables du fichier .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "La clé GEMINI_API_KEY est introuvable dans le fichier .env"
    )

client = genai.Client(api_key=API_KEY)


def generate_exam(course_content, num_questions=10, difficulty="moyen"):
    """
    Génère un QCM avec corrigé à partir du contenu d'un cours.
    """

    # Vérifier le nombre de questions
    if not isinstance(num_questions, int) or not 1 <= num_questions <= 50:
        raise ValueError(
            "Le nombre de questions doit être compris entre 1 et 50."
        )

    # Vérifier le niveau de difficulté
    if not isinstance(difficulty, str):
        raise ValueError("Le niveau doit être facile, moyen ou difficile.")

    difficulty = difficulty.lower().strip()

    if difficulty not in ["facile", "moyen", "difficile"]:
        raise ValueError("Le niveau doit être facile, moyen ou difficile.")

    if not isinstance(course_content, str) or not course_content.strip():
        raise ValueError("Le contenu du cours est vide.")

    prompt = f"""
Tu es un enseignant expérimenté spécialisé dans la création de QCM.

Niveau de difficulté demandé : {difficulty}

Adapte les questions selon ce niveau :
- Facile : questions directes sur les définitions et les notions de base.
- Moyen : questions de compréhension et d'application des connaissances.
- Difficile : questions d'analyse, de comparaison et de raisonnement.

À partir du contenu du cours suivant, génère exactement
{num_questions} questions QCM.

Pour chaque question, donne :
- Une question claire.
- Quatre propositions : A, B, C et D.
- Une seule bonne réponse.
- Une explication détaillée de la bonne réponse.

Respecte strictement le contenu du cours.
N'invente aucune information.
Ne pose pas de questions dont la réponse ne figure pas dans le cours.

Retourne uniquement un JSON valide, sans texte supplémentaire,
sous cette forme :

{{
    "questions": [
        {{
            "question": "Texte de la question",
            "options": {{
                "A": "Proposition A",
                "B": "Proposition B",
                "C": "Proposition C",
                "D": "Proposition D"
            }},
            "correct_answer": "A",
            "explanation": "Explication de la réponse"
        }}
    ]
}}

CONTENU DU COURS :
{course_content}
"""

    try:
        response = None

        # Réessayer en cas de surcharge temporaire de Gemini
        for tentative in range(3):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash",
                    contents=prompt
                )
                break

            except Exception as e:
                if "503" in str(e) and tentative < 2:
                    print(
                        f"Gemini est temporairement surchargé. "
                        f"Nouvelle tentative {tentative + 1}/2..."
                    )
                    time.sleep(5)
                else:
                    raise

        if response is None or not response.text:
            raise ValueError("Gemini n'a retourné aucune réponse.")

        result = response.text.strip()

        # Supprimer les balises Markdown si Gemini en ajoute
        if result.startswith("```"):
            result = result.split("\n", 1)[1]
            result = result.rsplit("```", 1)[0].strip()

        exam = json.loads(result)

        # Vérifier la structure générale
        if not isinstance(exam, dict) or "questions" not in exam:
            raise ValueError("Format JSON invalide.")

        if not isinstance(exam["questions"], list):
            raise ValueError("La liste des questions est invalide.")

        if len(exam["questions"]) != num_questions:
            raise ValueError(
                "Le nombre de questions générées est incorrect."
            )

        # Vérifier chaque question
        for question in exam["questions"]:

            if not isinstance(question, dict):
                raise ValueError("Format d'une question invalide.")

            required_keys = [
                "question",
                "options",
                "correct_answer",
                "explanation"
            ]

            if not all(key in question for key in required_keys):
                raise ValueError(
                    "Une question contient des champs manquants."
                )

            if not isinstance(question["options"], dict):
                raise ValueError("Les propositions sont invalides.")

            if set(question["options"].keys()) != {"A", "B", "C", "D"}:
                raise ValueError(
                    "Chaque question doit avoir quatre propositions."
                )

            if question["correct_answer"] not in ["A", "B", "C", "D"]:
                raise ValueError("La bonne réponse est invalide.")

        return exam

    except Exception as e:
        raise RuntimeError(
            f"Erreur lors de la génération du QCM : {e}"
        ) from e 
  
