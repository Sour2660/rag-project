import faiss
import numpy as np


class FAISSVectorStore:
    """
    Handles storing and searching embeddings using FAISS.
    """

    def __init__(self, dimension: int):
        """
        Initialize FAISS index.

        Parameters
        ----------
        dimension : int
            Dimension of embedding vectors.
        """

        self.dimension = dimension

        # Inner Product index.
        # Since embeddings are normalized,
        # Inner Product == Cosine Similarity
        self.index = faiss.IndexFlatIP(dimension)

        # Store original text chunks
        self.documents = []

    def add_documents(
        self,
        embeddings: np.ndarray,
        documents: list[str]
    ):
        """
        Add embeddings and corresponding documents.
        """

        embeddings = embeddings.astype("float32")

        self.index.add(embeddings)

        self.documents.extend(documents)

    def search(
        self,
        query_embedding: np.ndarray,
        top_k: int = 5
    ):
        """
        Search similar documents.
        """

        query_embedding = np.array(
            [query_embedding],
            dtype="float32"
        )

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for score, idx in zip(scores[0], indices[0]):

            if idx == -1:
                continue

            results.append(
                {
                    "document": self.documents[idx],
                    "score": float(score),
                    "index": int(idx),
                }
            )

        return results