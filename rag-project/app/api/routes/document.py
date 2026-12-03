from fastapi import APIRouter, HTTPException

from app.metadata.metadata_store import MetadataStore

router = APIRouter(tags=["Documents"])

metadata_store = MetadataStore()
metadata_store.load("data/metadata/metadata.json")


@router.get("/documents")
def get_documents():
    """
    Return all uploaded documents.
    """

    documents = metadata_store.get_all()

    return {
        "total": len(documents),
        "documents": [
            doc.to_dict()
            for doc in documents
        ],
    }


@router.get("/documents/{document_id}")
def get_document(document_id: str):

    for doc in metadata_store.get_all():

        if doc.id == document_id:
            return doc.to_dict()

    raise HTTPException(
        status_code=404,
        detail="Document not found",
    )


@router.delete("/documents/{document_id}")
def delete_document(document_id: str):

    docs = metadata_store.get_all()

    new_docs = [
        doc
        for doc in docs
        if doc.id != document_id
    ]

    if len(new_docs) == len(docs):
        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

    metadata_store.documents = new_docs

    metadata_store.save(
        "data/metadata/metadata.json"
    )

    return {
        "message": "Document deleted successfully"
    }


@router.delete("/documents")
def delete_all_documents():

    metadata_store.documents = []

    metadata_store.save(
        "data/metadata/metadata.json"
    )

    return {
        "message": "All metadata deleted"
    }