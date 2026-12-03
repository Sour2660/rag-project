import json
import os

from app.models.document import Document


class MetadataStore:
    """
    Stores metadata for all document chunks.
    """

    def __init__(self):
        self.documents = []

    def add_document(
        self,
        document: Document,
    ):
        """
        Add metadata.
        """

        self.documents.append(document)

    def get_all(self):
        """
        Return all documents.
        """

        return self.documents

    def total_documents(self):
        """
        Total metadata entries.
        """

        return len(self.documents)

    def save(
        self,
        path: str,
    ):
        """
        Save metadata to JSON.
        """

        os.makedirs(
            os.path.dirname(path),
            exist_ok=True,
        )

        with open(
            path,
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                [doc.to_dict() for doc in self.documents],
                file,
                indent=4,
            )

    def load(
        self,
        path: str,
    ):
        """
        Load metadata from JSON.
        """

        if not os.path.exists(path):
            return

        with open(
            path,
            "r",
            encoding="utf-8",
        ) as file:

            data = json.load(file)

        self.documents = [
            Document(
                text=item["text"],
                file_name=item["file_name"],
                page=item["page"],
                chunk_number=item["chunk_number"],
                id=item["id"],
                created_at=item["created_at"],
            )
            for item in data
        ]