from app.embeddings.embedder import EmbeddingModel
from app.metadata.metadata_store import MetadataStore
from app.services.ingestion_service import IngestionService
from app.vectorstore.faiss_store import FAISSVectorStore

embedder = EmbeddingModel()

vector_store = FAISSVectorStore(384)

metadata_store = MetadataStore()

service = IngestionService(
    embedder,
    vector_store,
    metadata_store,
)

result = service.ingest(
    "data/raw/sample.txt"
)

print(result)