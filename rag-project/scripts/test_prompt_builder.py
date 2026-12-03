from app.embeddings.embedder import EmbeddingModel
from app.retriever.retriever import Retriever
from app.vectorstore.faiss_store import FAISSVectorStore
from app.llm.prompt_builder import PromptBuilder

documents = [
    "Python is a programming language.",
    "FastAPI is used for building APIs.",
    "FAISS is used for similarity search.",
    "RAG combines retrieval with generation.",
    "MongoDB is a NoSQL database."
]

embedder = EmbeddingModel()

embeddings = embedder.embed_documents(documents)

vector_store = FAISSVectorStore(
    embeddings.shape[1]
)

vector_store.add_documents(
    embeddings,
    documents
)

retriever = Retriever(
    embedder,
    vector_store
)

results = retriever.retrieve(
    "What is FAISS?",
    top_k=3
)

builder = PromptBuilder()

prompt = builder.build_prompt(
    question="What is FAISS?",
    retrieved_documents=results
)

print("\n========== GENERATED PROMPT ==========\n")
print(prompt)