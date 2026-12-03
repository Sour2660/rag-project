from app.embeddings.embedder import EmbeddingModel
from app.vectorstore.faiss_store import FAISSVectorStore
from app.retriever.retriever import Retriever
from app.llm.prompt_builder import PromptBuilder
from app.llm.generator import OllamaGenerator
from app.services.rag_service import RAGService


documents = [
    "Python is a programming language.",
    "FastAPI is used for building APIs.",
    "FAISS is a library used for vector similarity search.",
    "RAG combines retrieval and generation.",
    "MongoDB is a NoSQL database."
]

embedder = EmbeddingModel()

embeddings = embedder.embed_documents(documents)

vector_store = FAISSVectorStore(embeddings.shape[1])

vector_store.add_documents(
    embeddings,
    documents
)

retriever = Retriever(
    embedder,
    vector_store
)

prompt_builder = PromptBuilder()

generator = OllamaGenerator()

rag = RAGService(
    retriever,
    prompt_builder,
    generator
)

result = rag.ask(
    "Explain FAISS."
)

print("\n========== QUESTION ==========\n")
print(result["question"])

print("\n========== RETRIEVED DOCUMENTS ==========\n")
for doc in result["retrieved_documents"]:
    print(doc)

print("\n========== GENERATED PROMPT ==========\n")
print(result["prompt"])

print("\n========== FINAL ANSWER ==========\n")
print(result["answer"])