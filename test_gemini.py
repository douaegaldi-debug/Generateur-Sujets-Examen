from ai_generator import generate_exam

cours = """
Python est un langage de programmation interprété.
Il utilise des variables pour stocker des données.
Une fonction est définie avec le mot-clé def.
"""

try:
    resultat = generate_exam(cours, num_questions=3)

    for i, question in enumerate(resultat["questions"], 1):
        print(f"\nQuestion {i} : {question['question']}")

        for lettre, option in question["options"].items():
            print(f"{lettre}. {option}")

        print("Bonne réponse :", question["correct_answer"])
        print("Explication :", question["explanation"])

except Exception as e:
    print("Erreur :", e)
