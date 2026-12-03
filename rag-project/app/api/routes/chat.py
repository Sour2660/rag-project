from fastapi import APIRouter, HTTPException

from app.schemas.query_schema import QueryRequest

from app.embeddings.embedder import EmbeddingModel
from app.vectorstore.faiss_store import FAISSVectorStore
from app.retriever.retriever import Retriever
from app.llm.prompt_builder import PromptBuilder
from app.llm.generator import OllamaGenerator
from app.services.rag_service import RAGService

from app.config import (
    EMBEDDING_DIMENSION,
    FAISS_INDEX_PATH,
    DOCUMENTS_PATH,
)

router = APIRouter(tags=["Chat"])

embedder = EmbeddingModel()

vector_store = FAISSVectorStore(EMBEDDING_DIMENSION)

vector_store.load_index(
    FAISS_INDEX_PATH,
    DOCUMENTS_PATH,
)

retriever = Retriever(
    embedder=embedder,
    vector_store=vector_store,
)

prompt_builder = PromptBuilder()

generator = OllamaGenerator()

rag_service = RAGService(
    retriever=retriever,
    prompt_builder=prompt_builder,
    generator=generator,
)


@router.post("/chat")
def chat(request: QueryRequest):

    try:

        response = rag_service.ask(
            request.question
        )

        return response

    except Exception as e:

        print("=" * 60)
        print("ERROR OCCURRED")
        import traceback
        traceback.print_exc()
        print("=" * 60)

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )