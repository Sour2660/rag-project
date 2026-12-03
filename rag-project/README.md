Documents
      │
      ▼
Chunks
      │
      ▼
Embeddings
      │
      ▼
FAISS Index
      │
      ▼
User Question
      │
      ▼
Question Embedding
      │
      ▼
Similarity Search
      │
      ▼
Top 5 Chunks

=====================
Chunks
     ↓
Embeddings
     ↓
FAISS
     ↓
Retriever
     ↓
LLM

======
User Question
       │
       ▼
Retriever
       │
       ▼
Embedding Model
       │
       ▼
Vector Store (FAISS)
       │
       ▼
Relevant Chunks
       │
       ▼
Prompt Builder
       │
       ▼
LLM
       │
       ▼
Generated Answer

============ RAG ================
User Question
       │
       ▼
Retriever
       │
       ▼
Embedding Model
       │
       ▼
FAISS
       │
       ▼
Relevant Chunks
       │
       ▼
Prompt Builder
       │
       ▼
LLM
       │
       ▼
Generated Answer



==================

Upload PDF
      │
      ▼
Loader
      │
      ▼
Cleaner
      │
      ▼
Chunker
      │
      ▼
Embeddings
      │
      ▼
FAISS
      │
      ▼
Retriever
      │
      ▼
Prompt Builder
      │
      ▼
LLM
      │
      ▼
Answer