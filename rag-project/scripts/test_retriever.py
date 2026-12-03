from app.embeddings.embedder import EmbeddingModel
from app.retriever.retriever import Retriever
from app.vectorstore.faiss_store import FAISSVectorStore


documents = [
    "Python is a programming language.",
    "FastAPI is used for building APIs.",
    "FAISS is used for similarity search.",
    "RAG combines retrieval with generation.",
    "MongoDB is a NoSQL database.",
]

embedder = EmbeddingModel()

embeddings = embedder.embed_documents(documents)

vector_store = FAISSVectorStore(
    embeddings.shape[1]
)

vector_store.add_documents(
    embeddings,
    documents,
)

retriever = Retriever(
    embedder=embedder,
    vector_store=vector_store,
)

results = retriever.retrieve(
    query="What is FAISS?",
    top_k=3,
    score_threshold=0.10,
)

print("\n========== RETRIEVER RESULTS ==========\n")

for result in results:
    print(result)