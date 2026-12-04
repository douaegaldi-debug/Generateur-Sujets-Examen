def validate_quiz(data):
    """
    Vérifie que les données JSON respectent
    la structure demandée pour un examen.
    """

    errors = []

    # Vérifier que le résultat est un dictionnaire
    if not isinstance(data, dict):
        return ["Le résultat doit être un objet JSON."]

    # Vérifier la présence de questions
    questions = data.get("questions")

    if not isinstance(questions, list) or len(questions) == 0:
        return ["Le champ 'questions' doit être une liste non vide."]

    # Vérifier chaque question
    for index, question in enumerate(questions, start=1):

        if not isinstance(question, dict):
            errors.append(f"Question {index} : format incorrect.")
            continue

        # Vérifier le texte de la question
        if not isinstance(question.get("question"), str) or not question["question"].strip():
            errors.append(f"Question {index} : texte de question manquant.")

        # Vérifier les options
        options = question.get("options")

        if not isinstance(options, dict):
            errors.append(f"Question {index} : options manquantes.")
        else:
            if set(options.keys()) != {"A", "B", "C", "D"}:
                errors.append(f"Question {index} : il faut exactement 4 options A, B, C et D.")

            for key in ["A", "B", "C", "D"]:
                if not isinstance(options.get(key), str) or not options[key].strip():
                    errors.append(f"Question {index} : option {key} vide ou invalide.")

        # Vérifier la bonne réponse
        correct_answer = question.get("correct_answer")

        if correct_answer not in ["A", "B", "C", "D"]:
            errors.append(f"Question {index} : bonne réponse invalide.")

        # Vérifier l'explication
        if not isinstance(question.get("explanation"), str) or not question["explanation"].strip():
            errors.append(f"Question {index} : explication manquante.")

    return errors
