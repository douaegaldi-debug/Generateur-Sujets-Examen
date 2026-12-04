from pypdf import PdfReader
from ai_generator import generate_exam


def extract_pdf_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


try:
    print("Extraction du contenu PDF...")

    course_content = extract_pdf_text("cours_test.pdf")

    if not course_content.strip():
        raise ValueError("Le PDF ne contient aucun texte exploitable.")

    print("Extraction réussie !")

    niveaux = ["facile", "moyen", "difficile"]

    for niveau in niveaux:

        print("\n" + "=" * 60)
        print(f"NIVEAU DE DIFFICULTE : {niveau.upper()}")
        print("=" * 60)

        exam = generate_exam(
            course_content,
            num_questions=3,
            difficulty=niveau
        )

        for i, question in enumerate(exam["questions"], 1):

            print(f"\nQuestion {i} : {question['question']}")

            for lettre, option in question["options"].items():
                print(f"{lettre}. {option}")

            print("Bonne réponse :", question["correct_answer"])
            print("Explication :", question["explanation"])

except Exception as e:
    print("Erreur :", e)
