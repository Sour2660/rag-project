import os
import pickle
from typing import List

import faiss
import numpy as np


class FAISSVectorStore:
    """
    FAISS Vector Store

    Responsibilities:
    1. Store embeddings
    2. Perform similarity search
    3. Save FAISS index
    4. Load FAISS index
    5. Maintain original documents
    """

    def __init__(self, dimension: int):
        """
        Initialize FAISS Index.

        Args:
            dimension:
                Embedding dimension.
        """

        self.dimension = dimension

        self.index = faiss.IndexFlatIP(dimension)

        self.documents: List[str] = []

    # ---------------------------------------------------------
    # Add Documents
    # ---------------------------------------------------------

    def add_documents(
        self,
        embeddings: np.ndarray,
        documents: List[str],
    ):
        """
        Add embeddings and corresponding documents.
        """

        embeddings = np.array(
            embeddings,
            dtype=np.float32,
        )

        faiss.normalize_L2(embeddings)

        self.index.add(embeddings)

        self.documents.extend(documents)

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    def search(
        self,
        query_embedding,
        top_k: int = 5,
    ):
        """
        Search similar documents.
        """

        query_embedding = np.array(
            [query_embedding],
            dtype=np.float32,
        )

        faiss.normalize_L2(query_embedding)

        scores, indices = self.index.search(
            query_embedding,
            top_k,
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

    # ---------------------------------------------------------
    # Save Index
    # ---------------------------------------------------------

    def save_index(
        self,
        index_path: str,
        documents_path: str,
    ):
        """
        Save FAISS index and documents.
        """

        os.makedirs(
            os.path.dirname(index_path),
            exist_ok=True,
        )

        faiss.write_index(
            self.index,
            index_path,
        )

        with open(
            documents_path,
            "wb",
        ) as file:
            pickle.dump(
                self.documents,
                file,
            )

    # ---------------------------------------------------------
    # Load Index
    # ---------------------------------------------------------

    def load_index(
        self,
        index_path: str,
        documents_path: str,
    ):
        """
        Load FAISS index and documents.
        """

        if os.path.exists(index_path):

            self.index = faiss.read_index(
                index_path
            )

        if os.path.exists(documents_path):

            with open(
                documents_path,
                "rb",
            ) as file:

                self.documents = pickle.load(file)

    # ---------------------------------------------------------
    # Clear Store
    # ---------------------------------------------------------

    def clear(self):
        """
        Remove every stored vector.
        """

        self.index = faiss.IndexFlatIP(
            self.dimension
        )

        self.documents = []

    # ---------------------------------------------------------
    # Statistics
    # ---------------------------------------------------------

    def get_stats(self):
        """
        Return vector store statistics.
        """

        return {
            "dimension": self.dimension,
            "vectors": self.index.ntotal,
            "documents": len(self.documents),
        }