import pdfplumber
import io

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extrait le texte brut à partir du contenu binaire d'un fichier PDF.
    """
    text = ""
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += str(extracted) + "\n"
    except Exception as e:
        print(f"Erreur lors de l'extraction: {e}")
    return text.strip()
