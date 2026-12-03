import os
import shutil

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.embeddings.embedder import EmbeddingModel
from app.vectorstore.faiss_store import FAISSVectorStore
from app.metadata.metadata_store import MetadataStore
from app.services.ingestion_service import IngestionService

router = APIRouter()

# -------------------------
# Initialize Components
# -------------------------

embedder = EmbeddingModel()

vector_store = FAISSVectorStore(384)

metadata_store = MetadataStore()

# -------------------------
# Load Existing Data
# -------------------------

vector_store.load_index(
    index_path="data/vectorstore/index.faiss",
    documents_path="data/vectorstore/documents.pkl",
)

metadata_store.load(
    "data/metadata/metadata.json"
)

# -------------------------
# Create Service
# -------------------------

ingestion_service = IngestionService(
    embedder=embedder,
    vector_store=vector_store,
    metadata_store=metadata_store,
)

# -------------------------
# Upload Endpoint
# -------------------------

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    try:

        os.makedirs("data/raw", exist_ok=True)

        file_path = os.path.join(
            "data/raw",
            file.filename,
        )

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        result = ingestion_service.ingest(file_path)

        return result

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )