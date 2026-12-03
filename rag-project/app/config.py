from pathlib import Path

# ==========================================
# Project Paths
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

RAW_DATA_DIR = DATA_DIR / "raw"

VECTORSTORE_DIR = DATA_DIR / "vectorstore"

METADATA_DIR = DATA_DIR / "metadata"

# ==========================================
# Vector Store Files
# ==========================================

FAISS_INDEX_PATH = str(VECTORSTORE_DIR / "index.faiss")

DOCUMENTS_PATH = str(VECTORSTORE_DIR / "documents.pkl")

METADATA_PATH = str(METADATA_DIR / "metadata.json")

# ==========================================
# Embedding
# ==========================================

EMBEDDING_DIMENSION = 384

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# ==========================================
# LLM
# ==========================================

OLLAMA_URL = "http://localhost:11434"

OLLAMA_MODEL = "llama3.2"

TOP_K = 3