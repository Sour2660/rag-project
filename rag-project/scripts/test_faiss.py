from app.embeddings.embedder import EmbeddingModel
from app.vectorstore.faiss_store import FAISSVectorStore

documents = [
    "Python is a programming language.",
    "FastAPI is used for building APIs.",
    "FAISS is used for similarity search.",
    "RAG combines retrieval with generation.",
    "MongoDB is a NoSQL database."
]

embedder = EmbeddingModel()

embeddings = embedder.embed_documents(documents)

store = FAISSVectorStore(
    embeddings.shape[1]
)

store.add_documents(
    embeddings,
    documents
)

query = "What is FAISS?"

query_embedding = embedder.embed_text(query)

results = store.search(
    query_embedding,
    top_k=3
)

print("\n========== SEARCH RESULTS ==========\n")

for item in results:
    print(item)

print("\nSaving index...\n")

store.save("data/vectorstore")

print("Loading index...\n")

new_store = FAISSVectorStore(
    embeddings.shape[1]
)

new_store.load("data/vectorstore")

print("Loaded Documents:", len(new_store.documents))
print("Total Vectors:", new_store.index.ntotal)