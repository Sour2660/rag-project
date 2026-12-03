from app.metadata.metadata_store import MetadataStore
from app.models.document import Document

store = MetadataStore()

doc1 = Document(
    text="FAISS is a similarity search library.",
    file_name="python.pdf",
    page=1,
    chunk_number=1,
)

doc2 = Document(
    text="FastAPI is used for APIs.",
    file_name="fastapi.pdf",
    page=2,
    chunk_number=3,
)

store.add_document(doc1)
store.add_document(doc2)

print("\n===== BEFORE SAVE =====")
print("Total Documents:", store.total_documents())

store.save("data/metadata/metadata.json")

store = MetadataStore()

store.load("data/metadata/metadata.json")

print("\n===== AFTER LOAD =====")
print("Total Documents:", store.total_documents())

print("\n===== DOCUMENTS =====")

for doc in store.get_all():
    print(doc)