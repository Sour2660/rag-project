from typing import List

from app.embeddings.embedder import EmbeddingModel
from app.vectorstore.faiss_store import FAISSVectorStore


class Retriever:
    """
    Retrieves the most relevant document chunks
    from the FAISS vector store.
    """

    def __init__(
        self,
        embedder: EmbeddingModel,
        vector_store: FAISSVectorStore,
    ):
        """
        Initialize Retriever.

        Args:
            embedder:
                Embedding model.

            vector_store:
                FAISS vector store.
        """

        self.embedder = embedder
        self.vector_store = vector_store

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        score_threshold: float = 0.0,
    ) -> List[dict]:
        """
        Retrieve relevant documents.

        Args:
            query:
                User question.

            top_k:
                Number of results.

            score_threshold:
                Minimum similarity score.

        Returns:
            List of matching documents.
        """

        # Convert question into embedding
        query_embedding = self.embedder.embed_text(query)

        # Search FAISS
        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k,
        )

        # Apply score filtering
        filtered_results = []

        for item in results:
            if item["score"] >= score_threshold:
                filtered_results.append(item)

        return filtered_results