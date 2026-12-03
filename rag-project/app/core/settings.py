from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str
    DEBUG: bool

    OLLAMA_URL: str
    OLLAMA_MODEL: str

    EMBEDDING_MODEL: str
    VECTOR_DIMENSION: int

    TOP_K: int
    CHUNK_SIZE: int
    CHUNK_OVERLAP: int

    VECTOR_INDEX: str
    DOCUMENT_STORE: str
    METADATA_STORE: str
    UPLOAD_FOLDER: str

    class Config:
        env_file = ".env"


settings = Settings()