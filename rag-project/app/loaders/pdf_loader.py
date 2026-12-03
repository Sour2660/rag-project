#This file extracts text from PDF documents page by page.
from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path: str) -> str:
    """
    Load text from a PDF file.

    Args:
        file_path: Path to the PDF file

    Returns:
        Extracted text as a single string
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF file not found: {file_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("File must be a PDF")

    reader = PdfReader(str(path))
    text_parts = []

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text_parts.append(page_text)

    return "\n".join(text_parts)