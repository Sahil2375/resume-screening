import io
import re
from typing import Dict

import pdfplumber
import spacy

from .config import settings


# Load spaCy model
nlp = spacy.load(settings.SPACY_MODEL)


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract raw text from a PDF file."""
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        pages = [page.extract_text() or "" for page in pdf.pages]
    return "\n".join(pages)


def parse_resume_text(text: str) -> Dict:
    """Parse resume text to extract names, emails, phone numbers."""
    doc = nlp(text)

    names = []
    emails = []
    phones = []

    # Extract entities using spaCy
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            names.append(ent.text)
        elif ent.label_ == "EMAIL":
            emails.append(ent.text)

    # Fallback regex extraction
    email_re = re.findall(r"[\w\.-]+@[\w\.-]+\.\w+", text)
    phone_re = re.findall(r"\+?\d[\d\s\-()]{6,}\d", text)

    return {
        "names": list(dict.fromkeys(names))[:3],
        "emails": list(dict.fromkeys(email_re or emails))[:3],
        "phones": list(dict.fromkeys(phone_re))[:3],
        "text": text
    }
