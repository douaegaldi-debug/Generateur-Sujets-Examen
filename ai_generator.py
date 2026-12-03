
import os
import json
from dotenv import load_dotenv
from google import genai

# Charger les variables du fichier .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("La clé GEMINI_API_KEY est introuvable dans le fichier .env")

client = genai.Client(api_key=API_KEY)


def generate_exam(course_content, num_questions=10):
    """
    Génère un QCM avec corrigé à partir d'un chapitre de cours.
    """

    prompt = f"""
    Tu es un enseignant expérimenté.

    À partir du contenu de cours suivant, génère exactement
    {num_questions} questions QCM.

    Pour chaque question, donne :
    - La question
    - Quatre propositions (A, B, C, D)
    - La bonne réponse
    - Une explication détaillée de la réponse

    Respecte strictement le contenu du cours.
    N'invente aucune information.

    Retourne uniquement un JSON valide sous cette forme :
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
                "explanation": "Explication"
            }}
        ]
    }}

    CONTENU DU COURS :
    {course_content}
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        result = response.text.strip()

        # Nettoyer les éventuelles balises Markdown
        if result.startswith("```"):
            result = result.split("\n", 1)[1]
            result = result.rsplit("```", 1)[0]

        exam = json.loads(result)

        return exam

    except Exception as e:
        raise RuntimeError(f"Erreur lors de la génération du QCM : {e}")
