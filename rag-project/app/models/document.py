from dataclasses import dataclass, field
from datetime import datetime
import uuid


@dataclass
class Document:
    """
    Represents a single document chunk.
    """

    text: str

    file_name: str

    page: int

    chunk_number: int

    id: str = field(default_factory=lambda: str(uuid.uuid4()))

    created_at: str = field(
        default_factory=lambda: datetime.utcnow().isoformat()
    )

    def to_dict(self):
        """
        Convert Document object into dictionary.
        """

        return {
            "id": self.id,
            "file_name": self.file_name,
            "page": self.page,
            "chunk_number": self.chunk_number,
            "created_at": self.created_at,
            "text": self.text,
        }