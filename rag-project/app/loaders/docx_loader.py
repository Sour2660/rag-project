#This file extracts text from Microsoft Word documents.
from pathlib import Path
from docx import Document


def load_docx(file_path: str) -> str:
    """
    Load text from a DOCX file.

    Args:
        file_path: Path to the DOCX file

    Returns:
        Extracted text as a single string
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"DOCX file not found: {file_path}")

    if path.suffix.lower() != ".docx":
        raise ValueError("File must be a DOCX file")

    doc = Document(str(path))
    text_parts = []

    for paragraph in doc.paragraphs:
        text = paragraph.text.strip()
        if text:
            text_parts.append(text)

    return "\n".join(text_parts)