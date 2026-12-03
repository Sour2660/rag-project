#This file reads plain text files.
from pathlib import Path


def load_txt(file_path: str) -> str:
    """
    Load text from a TXT file.

    Args:
        file_path: Path to the TXT file

    Returns:
        File content as string
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"TXT file not found: {file_path}")

    if path.suffix.lower() != ".txt":
        raise ValueError("File must be a TXT file")

    with open(path, "r", encoding="utf-8") as file:
        return file.read()