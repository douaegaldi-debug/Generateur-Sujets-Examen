from modules.pdf_extractor import extract_text_from_pdf
from modules.json_validator import validate_quiz


# Test 1 : vérifier l'extraction du PDF
def test_pdf_extraction():
    text = extract_text_from_pdf("test_files/cours_test.pdf")

    assert text != ""
    assert "Dummy PDF file" in text


# Test 2 : vérifier un JSON correct
def test_valid_json():
    quiz = {
        "questions": [
            {
                "question": "Qu'est-ce que Python ?",
                "options": {
                    "A": "Un langage",
                    "B": "Un ordinateur",
                    "C": "Un réseau",
                    "D": "Un système"
                },
                "correct_answer": "A",
                "explanation": "Python est un langage."
            }
        ]
    }

    errors = validate_quiz(quiz)

    assert errors == []


# Test 3 : vérifier un JSON incorrect
def test_invalid_json():
    quiz = {
        "questions": [
            {
                "question": "Qu'est-ce que Python ?",
                "options": {
                    "A": "Un langage",
                    "B": "Un ordinateur",
                    "C": "Un réseau",
                    "D": "Un système"
                },
                "correct_answer": "E",
                "explanation": "Python est un langage."
            }
        ]
    }

    errors = validate_quiz(quiz)

    assert len(errors) > 0
