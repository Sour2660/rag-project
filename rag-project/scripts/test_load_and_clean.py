from app.loaders.pdf_loader import load_pdf
from app.loaders.txt_loader import load_txt
from app.loaders.docx_loader import load_docx
from app.preprocessing.cleaner import clean_text
from app.preprocessing.chunker import chunk_text


def test_file(file_path: str):
    if file_path.endswith(".pdf"):
        raw_text = load_pdf(file_path)
    elif file_path.endswith(".txt"):
        raw_text = load_txt(file_path)
    elif file_path.endswith(".docx"):
        raw_text = load_docx(file_path)
    else:
        raise ValueError("Unsupported file type")

    print("\nRAW TEXT:\n", raw_text[:1000])

    cleaned = clean_text(raw_text)
    print("\nCLEANED TEXT:\n", cleaned[:1000])

    chunks = chunk_text(cleaned, chunk_size=500, overlap=100)
    print(f"\nTOTAL CHUNKS: {len(chunks)}")
    for i, chunk in enumerate(chunks[:3], start=1):
        print(f"\n--- CHUNK {i} ---\n{chunk}")


if __name__ == "__main__":
    test_file("data/raw/sample.txt")