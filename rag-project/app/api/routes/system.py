import requests

from fastapi import APIRouter

from app.config import (
    FAISS_INDEX_PATH,
    DOCUMENTS_PATH,
    EMBEDDING_DIMENSION,
    OLLAMA_MODEL,
)

from app.vectorstore.faiss_store import FAISSVectorStore

router = APIRouter(tags=["System"])


@router.get("/health")
def health():

    vector_store = FAISSVectorStore(EMBEDDING_DIMENSION)

    vector_store.load_index(
        FAISS_INDEX_PATH,
        DOCUMENTS_PATH,
    )

    ollama = "offline"

    try:

        requests.get(
            "http://localhost:11434/api/tags",
            timeout=2,
        )

        ollama = "running"

    except:

        pass

    return {
        "status": "healthy",
        "ollama": ollama,
        "vectors": vector_store.index.ntotal,
        "documents": len(vector_store.documents),
    }


@router.get("/stats")
def stats():

    vector_store = FAISSVectorStore(EMBEDDING_DIMENSION)

    vector_store.load_index(
        FAISS_INDEX_PATH,
        DOCUMENTS_PATH,
    )

    return {
        "embedding_dimension": EMBEDDING_DIMENSION,
        "vectors": vector_store.index.ntotal,
        "documents": len(vector_store.documents),
        "llm_model": OLLAMA_MODEL,
    }