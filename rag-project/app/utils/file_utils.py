#This file decides which loader to use based on file extension
from app.loaders.pdf_loader import load_pdf
from app.loaders.txt_loader import load_txt
from app.loaders.docx_loader import load_docx


def load_file(file_path: str) -> str:
    """
    Load text from a file based on its extension.
    """
    lower_path = file_path.lower()

    if lower_path.endswith(".pdf"):
        return load_pdf(file_path)
    elif lower_path.endswith(".txt"):
        return load_txt(file_path)
    elif lower_path.endswith(".docx"):
        return load_docx(file_path)
    else:
        raise ValueError("Unsupported file type. Use PDF, TXT, or DOCX.")