
import os
import uuid

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, session
)
from werkzeug.utils import secure_filename

from modules.pdf_extractor import extract_text_from_pdf
from modules.json_validator import validate_quiz
from ai_generator import generate_exam


app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "qcm_studio_cle_secrete")

UPLOAD_FOLDER = "/tmp/uploads"
ALLOWED_EXTENSIONS = {"pdf"}
MAX_CONTENT_LENGTH = 10 * 1024 * 1024

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def fichier_autorise(nom_fichier):
    return (
        "." in nom_fichier
        and nom_fichier.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def accueil():
    return render_template("index.html")


@app.route("/generer", methods=["POST"])
def generer():

    fichier = request.files.get("fichier")
    nombre = request.form.get("nombre", "5")
    difficulte = request.form.get("difficulte", "facile")

    if not fichier or fichier.filename == "":
        flash("Veuillez sélectionner un fichier PDF.", "danger")
        return redirect(url_for("accueil"))

    if not fichier_autorise(fichier.filename):
        flash("Format incorrect : veuillez choisir un fichier PDF.", "danger")
        return redirect(url_for("accueil"))

    try:
        nombre = int(nombre)
        if nombre not in [5, 10, 15, 20]:
            raise ValueError
    except ValueError:
        flash("Veuillez choisir un nombre de questions valide.", "danger")
        return redirect(url_for("accueil"))

    if difficulte not in ["facile", "moyen", "difficile"]:
        flash("Veuillez choisir un niveau de difficulté valide.", "danger")
        return redirect(url_for("accueil"))

    nom_securise = secure_filename(fichier.filename)
    nom_unique = f"{uuid.uuid4()}_{nom_securise}"
    chemin = os.path.join(app.config["UPLOAD_FOLDER"], nom_unique)

    try:
        fichier.save(chemin)

        # 1. Extraction du contenu PDF
        contenu_cours = extract_text_from_pdf(chemin)

        if not contenu_cours:
            raise ValueError(
                "Aucun texte n'a été extrait du PDF. "
                "Vérifiez que le document contient du texte et n'est pas un scan."
            )

        # 2. Génération des questions avec Gemini
        examen = generate_exam(
            course_content=contenu_cours,
            num_questions=nombre,
            difficulty=difficulte
        )

        # 3. Validation de la structure JSON
        erreurs = validate_quiz(examen)

        if erreurs:
            raise ValueError(
                "Le QCM généré est invalide : " + " ".join(erreurs)
            )

        if len(examen["questions"]) != nombre:
            raise ValueError("Le nombre de questions générées est incorrect.")

        # 4. Préparation des questions pour quiz.html
        questions = []

        for question in examen["questions"]:
            questions.append({
                "question": question["question"],
                "options": [
                    f"{lettre}. {texte}"
                    for lettre, texte in question["options"].items()
                ],
                "correcte": (
                    f'{question["correct_answer"]}. '
                    f'{question["options"][question["correct_answer"]]}'
                ),
                "explication": question["explanation"]
            })

        # Conserver les réponses correctes côté serveur
        session["questions"] = questions
        session["difficulte"] = difficulte

        return render_template(
            "quiz.html",
            questions=questions,
            difficulte=difficulte
        )

    except Exception as e:
        app.logger.exception("Erreur pendant la génération du QCM")
        flash(f"Impossible de générer le QCM : {e}", "danger")
        return redirect(url_for("accueil"))

    finally:
        # Supprimer le PDF temporaire après son traitement
        if os.path.exists(chemin):
            os.remove(chemin)


@app.route("/valider", methods=["POST"])
def valider():

    questions = session.get("questions")

    if not questions:
        flash("Aucun questionnaire à corriger. Veuillez générer un QCM.", "warning")
        return redirect(url_for("accueil"))

    score = 0
    corrections = []

    for i, question in enumerate(questions):
        reponse_etudiant = request.form.get(f"q{i}")
        bonne_reponse = question["correcte"]

        est_correcte = reponse_etudiant == bonne_reponse

        if est_correcte:
            score += 1

        corrections.append({
            "question": question["question"],
            "reponse_etudiant": reponse_etudiant or "Aucune réponse",
            "bonne_reponse": bonne_reponse,
            "est_correcte": est_correcte,
            "explication": question["explication"]
        })

    total = len(questions)

    session.pop("questions", None)
    session.pop("difficulte", None)

    return render_template(
        "result.html",
        score=score,
        total=total,
        corrections=corrections
    )


@app.errorhandler(413)
def fichier_trop_volumineux(erreur):
    flash("Le fichier est trop volumineux. La taille maximale est de 10 Mo.", "danger")
    return redirect(url_for("accueil"))


if __name__ == "__main__":
    app.run(debug=True)
