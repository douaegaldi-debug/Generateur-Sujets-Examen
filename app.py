import os
import uuid

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash
)
from werkzeug.utils import secure_filename


app = Flask(__name__)
app.secret_key = "qcm_studio_cle_secrete"

# Configuration
UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf"}
MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10 Mo

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# Questions de démonstration
banque_questions = [
    {
        "question": "Quel est le rôle principal d'un système d'exploitation ?",
        "options": [
            "Gérer les ressources de l'ordinateur",
            "Créer uniquement des documents",
            "Naviguer sur Internet",
            "Remplacer le processeur"
        ],
        "correcte": "Gérer les ressources de l'ordinateur",
        "explication": "Le système d'exploitation gère le matériel, les logiciels et les ressources de l'ordinateur."
    },
    {
        "question": "Que signifie HTML ?",
        "options": [
            "High Text Machine Language",
            "HyperText Markup Language",
            "Home Tool Markup Language",
            "Hyper Transfer Main Link"
        ],
        "correcte": "HyperText Markup Language",
        "explication": "HTML est le langage de balisage utilisé pour structurer les pages web."
    },
    {
        "question": "Quel langage est principalement utilisé avec Flask ?",
        "options": [
            "Java",
            "C++",
            "Python",
            "PHP"
        ],
        "correcte": "Python",
        "explication": "Flask est un micro-framework web écrit en Python."
    },
    {
        "question": "Que signifie PDF ?",
        "options": [
            "Portable Document Format",
            "Personal Data File",
            "Program Document Function",
            "Public Digital Form"
        ],
        "correcte": "Portable Document Format",
        "explication": "PDF est un format de document conçu pour conserver une présentation stable."
    },
    {
        "question": "Quelle méthode HTTP est généralement utilisée pour envoyer un formulaire ?",
        "options": [
            "GET",
            "POST",
            "OPEN",
            "SEND"
        ],
        "correcte": "POST",
        "explication": "La méthode POST permet d'envoyer des données au serveur."
    }
]


def fichier_autorise(nom_fichier):
    return (
        "." in nom_fichier
        and nom_fichier.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# Page d'accueil
@app.route("/")
def accueil():
    return render_template("index.html")


# Réception du formulaire PDF
@app.route("/generer", methods=["POST"])
def generer():

    fichier = request.files.get("fichier")
    nombre = request.form.get("nombre", "5")
    difficulte = request.form.get("difficulte", "facile")

    if not fichier or fichier.filename == "":
        flash("Veuillez sélectionner un fichier PDF.")
        return redirect(url_for("accueil"))

    if not fichier_autorise(fichier.filename):
        flash("Format incorrect : veuillez choisir un fichier PDF.")
        return redirect(url_for("accueil"))

    nom_securise = secure_filename(fichier.filename)
    nom_unique = str(uuid.uuid4()) + "_" + nom_securise

    chemin = os.path.join(app.config["UPLOAD_FOLDER"], nom_unique)
    fichier.save(chemin)

    # Vérification du nombre demandé
    try:
        nombre = int(nombre)
    except ValueError:
        nombre = 5

    if nombre not in [5, 10, 15, 20]:
        nombre = 5

    # Pour cette première version, nous avons 5 questions de démonstration.
    questions = banque_questions[:nombre]

    return render_template(
        "quiz.html",
        questions=questions,
        difficulte=difficulte
    )


# Correction des réponses et calcul du score
@app.route("/valider", methods=["POST"])
def valider():

    score = 0
    corrections = []

    for i, question in enumerate(banque_questions):

        reponse_etudiant = request.form.get(f"q{i}")

        est_correcte = (
            reponse_etudiant == question["correcte"]
        )

        if est_correcte:
            score += 1

        corrections.append({
            "question": question["question"],
            "reponse_etudiant": reponse_etudiant or "Aucune réponse",
            "bonne_reponse": question["correcte"],
            "est_correcte": est_correcte,
            "explication": question["explication"]
        })

    total = len(corrections)

    return render_template(
        "result.html",
        score=score,
        total=total,
        corrections=corrections
    )


# Gestion des fichiers trop volumineux
@app.errorhandler(413)
def fichier_trop_volumineux(erreur):
    flash("Le fichier est trop volumineux. La taille maximale est de 10 Mo.")
    return redirect(url_for("accueil"))


if __name__ == "__main__":
    app.run(debug=True)
