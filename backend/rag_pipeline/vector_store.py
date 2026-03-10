import os
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from rag_pipeline.embeddings import get_embedding_model

BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_DIR = os.path.dirname(BACKEND_DIR)
KNOWLEDGE_BASE_DIR = os.path.join(PROJECT_DIR, "knowledge_base")
CHROMA_PERSIST_DIR = os.path.join(BACKEND_DIR, "chroma_db")

_vector_store = None


def initialize_vector_store() -> Chroma:
    """Load knowledge base documents into ChromaDB and return the vector store."""
    global _vector_store
    embeddings = get_embedding_model()

    # Reuse existing persisted store if available
    if os.path.exists(CHROMA_PERSIST_DIR) and os.listdir(CHROMA_PERSIST_DIR):
        _vector_store = Chroma(
            persist_directory=CHROMA_PERSIST_DIR,
            embedding_function=embeddings,
        )
        return _vector_store

    # Load and split knowledge base documents
    loader = DirectoryLoader(
        KNOWLEDGE_BASE_DIR,
        glob="**/*.txt",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"},
    )
    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    chunks = text_splitter.split_documents(documents)

    _vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PERSIST_DIR,
    )

    return _vector_store


def get_vector_store() -> Chroma:
    """Return the singleton vector store, initializing it if needed."""
    global _vector_store
    if _vector_store is None:
        _vector_store = initialize_vector_store()
    return _vector_store


def search_knowledge_base(query: str, k: int = 3):
    """Search the knowledge base for documents relevant to the query."""
    store = get_vector_store()
    return store.similarity_search(query, k=k)
