# Générateur de sujets d'examen

**Application intelligente de génération automatique de QCM et de leurs corrigés à partir de chapitres de cours.**

## 1. Présentation du projet

Le projet « Générateur de sujets d'examen » consiste à développer une application web capable de générer automatiquement des questionnaires à choix multiples (QCM) ainsi que leurs corrigés à partir d'un chapitre de cours fourni par l'utilisateur au format PDF.

L'application exploite un modèle de langage (LLM) à travers une API d'intelligence artificielle. Elle utilise des techniques de Prompt Engineering afin de guider la génération des questions et organise les résultats dans un format JSON structuré pour faciliter leur validation et leur exploitation.

## 2. Objectif du projet

L'objectif principal est d'automatiser la création de sujets d'examen à partir de supports pédagogiques.

L'application permet de :
- Importer un chapitre de cours au format PDF.
- Extraire le contenu textuel du document.
- Générer automatiquement des QCM à partir du contenu fourni.
- Produire les réponses correctes et leurs explications.
- Présenter le questionnaire à l'utilisateur.
- Afficher le corrigé et le score à la fin du test.

## 3. Technologies et concepts principaux

### 3.1 Prompt Engineering

Conception de prompts adaptés pour guider le modèle d'intelligence artificielle dans la génération des QCM, en précisant notamment le nombre de questions, le niveau de difficulté, la structure attendue et les règles à respecter.

### 3.2 Génération structurée en JSON

Organisation des résultats générés par le modèle dans un format JSON structuré contenant :
- Les questions.
- Les propositions de réponses.
- La bonne réponse.
- L'explication de la correction.

Une validation est effectuée pour vérifier la conformité des données générées.

### 3.3 LLM API

Utilisation de l'API Google Gemini pour communiquer avec un grand modèle de langage (LLM), analyser le contenu du cours et générer automatiquement les questions et leurs corrigés.

## 4. Outils et technologies de réalisation

| Outil | Rôle |
|---|---|
| Python | Langage de programmation principal |
| Flask | Développement de l'application web |
| Google Gemini API | Accès au modèle de langage |
| PyPDF | Extraction du texte des fichiers PDF |
| HTML / CSS | Réalisation de l'interface web |
| JavaScript | Gestion des interactions de l'interface |

## 5. Architecture du projet

```text
Generateur-Sujets-Examen/
│
├── app.py
├── ai_generator.py
│
├── modules/
│   ├── pdf_extractor.py
│   └── json_validator.py
│
├── templates/
│   ├── index.html
│   ├── quiz.html
│   └── result.html
│
├── static/
│   └── style.css
│
├── test_pdf.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. Fonctionnement de l'application

Le fonctionnement général suit les étapes suivantes :

1. L'utilisateur importe un chapitre de cours au format PDF.
2. L'application extrait automatiquement le texte du document.
3. Les paramètres de génération sont définis : nombre de questions et niveau de difficulté.
4. Un prompt est préparé et envoyé à l'API Google Gemini.
5. Le modèle génère les questions et les corrigés sous forme de JSON structuré.
6. Le résultat JSON est vérifié et validé.
7. Le QCM est affiché sur l'interface web.
8. L'utilisateur répond aux questions.
9. L'application calcule le score et affiche le corrigé avec les explications.

## 7. Installation et configuration

### Prérequis

- Python installé.
- Une connexion Internet.
- Une clé API Google Gemini.

### Étape 1 : Cloner le dépôt

```bash
git clone https://github.com/douaegaldi-debug/Generateur-Sujets-Examen.git
cd Generateur-Sujets-Examen
```

### Étape 2 : Créer un environnement virtuel

```bash
python -m venv venv
```

### Étape 3 : Activer l'environnement virtuel

Sous Linux :

```bash
source venv/bin/activate
```

### Étape 4 : Installer les dépendances

```bash
pip install -r requirements.txt
```

### Étape 5 : Configurer l'API Gemini

Créer un fichier `.env` à la racine du projet :

```env
GEMINI_API_KEY=votre_cle_api
```

Remplacer `votre_cle_api` par votre propre clé API Google Gemini.

**Important :** le fichier `.env` contient une information confidentielle et ne doit pas être publié sur GitHub.

## 8. Lancement de l'application

Exécuter la commande :

```bash
python app.py
```

Ouvrir ensuite le navigateur à l'adresse :

```text
http://127.0.0.1:5000
```
## 9. Déploiement en ligne

L'application est déployée sur la plateforme Vercel et accessible à partir du lien suivant :

https://generateur-sujets-examen.vercel.app/

## 10. Utilisation

1. Accéder à la page d'accueil.
2. Sélectionner un chapitre de cours au format PDF.
3. Choisir le nombre de questions souhaité.
4. Sélectionner le niveau de difficulté.
5. Lancer la génération du QCM.
6. Répondre aux questions.
7. Consulter le score et le corrigé détaillé.

## 11. Réalisation du projet

Projet réalisé dans le cadre d'un travail académique en groupe de trois membres.

- **Maroua :** conception du module d'intelligence artificielle, Prompt Engineering et génération structurée des QCM avec Gemini.
- **Douae :** développement de l'interface web et intégration avec Flask.
- **Widad :** extraction des fichiers PDF et réalisation des tests et validations.

---

**Générateur de sujets d'examen — De vos cours à vos sujets d'examen, automatiquement.**
