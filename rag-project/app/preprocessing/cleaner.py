#This file cleans messy text after extraction from PDF, TXT, or DOCX.
import re


def clean_text(text: str) -> str:
    """
    Clean raw extracted text.

    Steps:
    - remove extra spaces
    - normalize line breaks
    - remove repeated blank lines
    - trim unwanted spaces
    """
    if not text:
        return ""

    # Replace multiple spaces/tabs with single space
    text = re.sub(r"[ \t]+", " ", text)

    # Remove extra line breaks
    text = re.sub(r"\n\s*\n+", "\n\n", text)

    # Remove spaces before/after line breaks
    text = re.sub(r"\s*\n\s*", "\n", text)

    # Trim final spaces
    text = text.strip()

    return text