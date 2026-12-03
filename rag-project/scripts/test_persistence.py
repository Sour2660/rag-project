from app.embeddings.embedder import EmbeddingModel
from app.vectorstore.faiss_store import FAISSVectorStore

INDEX_PATH = "data/vectorstore/index.faiss"
DOC_PATH = "data/vectorstore/documents.pkl"

embedder = EmbeddingModel()

documents = [
    "Python is a programming language.",
    "FastAPI is used for backend development.",
    "FAISS performs vector similarity search.",
    "React is a frontend library.",
]

embeddings = embedder.embed_documents(documents)

store = FAISSVectorStore(384)

store.add_documents(
    embeddings,
    documents,
)

print("\n===== BEFORE SAVE =====")
print(store.get_stats())

store.save_index(
    INDEX_PATH,
    DOC_PATH,
)

print("\nIndex Saved Successfully!")

store.clear()

print("\n===== AFTER CLEAR =====")
print(store.get_stats())

store.load_index(
    INDEX_PATH,
    DOC_PATH,
)

print("\n===== AFTER LOAD =====")
print(store.get_stats())

results = store.search(
    embedder.embed_text("What is FAISS?"),
    top_k=3,
)

print("\n===== SEARCH AFTER LOAD =====")

for item in results:
    print(item)