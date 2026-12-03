from app.embeddings.embedder import EmbeddingModel

embedder = EmbeddingModel()

text = "Python is a programming language."

embedding = embedder.embed_text(text)

print("Embedding dimension:", len(embedding))
print()
print(embedding[:10])