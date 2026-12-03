from app.vectorstore.faiss_store import FAISSVectorStore

store = FAISSVectorStore(384)

print("Dimension :", store.dimension)
print("Documents :", store.documents)
print("Total vectors :", store.index.ntotal)