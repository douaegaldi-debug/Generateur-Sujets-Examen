from pypdf import PdfReader
import re
import os


def extract_text_from_pdf(pdf_path):
    """
    Extrait le texte de toutes les pages d'un fichier PDF.
    """

    # Vérifier que le fichier existe
    if not os.path.exists(pdf_path):
        raise FileNotFoundError("Le fichier PDF n'existe pas.")

    # Ouvrir le PDF
    reader = PdfReader(pdf_path)

    # Extraire le texte de chaque page
    extracted_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            extracted_text += text + "\n"

    # Nettoyer le texte
    extracted_text = re.sub(r'[ \t]+', ' ', extracted_text)
    extracted_text = re.sub(r'\n{3,}', '\n\n', extracted_text)

    return extracted_text.strip()
