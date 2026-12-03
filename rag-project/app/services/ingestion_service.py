from pathlib import Path

from app.loaders.pdf_loader import load_pdf
from app.loaders.txt_loader import load_txt
from app.loaders.docx_loader import load_docx

from app.preprocessing.cleaner import clean_text
from app.preprocessing.chunker import chunk_text

from app.embeddings.embedder import EmbeddingModel
from app.vectorstore.faiss_store import FAISSVectorStore
from app.metadata.metadata_store import MetadataStore

from app.models.document import Document


class IngestionService:

    def __init__(
        self,
        embedder: EmbeddingModel,
        vector_store: FAISSVectorStore,
        metadata_store: MetadataStore,
    ):
        self.embedder = embedder
        self.vector_store = vector_store
        self.metadata_store = metadata_store

    def ingest(self, file_path: str):

        # -----------------------------
        # Load File
        # -----------------------------

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            text = load_pdf(file_path)

        elif extension == ".txt":
            text = load_txt(file_path)

        elif extension == ".docx":
            text = load_docx(file_path)

        else:
            raise ValueError(f"Unsupported file type: {extension}")

        # -----------------------------
        # Clean Text
        # -----------------------------

        cleaned_text = clean_text(text)

        # -----------------------------
        # Chunk Text
        # -----------------------------

        chunks = chunk_text(cleaned_text)

        documents = []

        for i, chunk in enumerate(chunks):

            doc = Document(
                text=chunk,
                file_name=Path(file_path).name,
                page=1,
                chunk_number=i + 1,
            )

            documents.append(doc)
            self.metadata_store.add_document(doc)

        # -----------------------------
        # Generate Embeddings
        # -----------------------------

        embeddings = self.embedder.embed_documents(
            [doc.text for doc in documents]
        )

        # -----------------------------
        # Debug Information
        # -----------------------------

        print("=" * 60)
        print("INGEST START")
        print("File               :", Path(file_path).name)
        print("Chunks             :", len(documents))
        print("Embeddings         :", len(embeddings))
        print("Vectors BEFORE     :", self.vector_store.index.ntotal)
        print("Documents BEFORE   :", len(self.vector_store.documents))

        # -----------------------------
        # Add to Vector Store
        # -----------------------------

        self.vector_store.add_documents(
            embeddings,
            [doc.text for doc in documents],
        )

        print("Vectors AFTER      :", self.vector_store.index.ntotal)
        print("Documents AFTER    :", len(self.vector_store.documents))
        print("=" * 60)

        # -----------------------------
        # Save Metadata
        # -----------------------------

        self.metadata_store.save(
            "data/metadata/metadata.json"
        )

        # -----------------------------
        # Save FAISS
        # -----------------------------

        self.vector_store.save_index(
            "data/vectorstore/index.faiss",
            "data/vectorstore/documents.pkl",
        )

        # -----------------------------
        # Response
        # -----------------------------

        return {
            "status": "success",
            "file": Path(file_path).name,
            "chunks": len(documents),
            "vectors": self.vector_store.index.ntotal,
            "metadata": self.metadata_store.total_documents(),
        }