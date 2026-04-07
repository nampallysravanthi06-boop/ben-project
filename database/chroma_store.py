import chromadb
from chromadb.utils import embedding_functions
import os

# Create a local directory for ChromaDB persistence
DB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "chroma_data")
os.makedirs(DB_DIR, exist_ok=True)

# Initialize ChromaDB client with persistence
client = chromadb.PersistentClient(path=DB_DIR)

# Using sentence-transformers (all-MiniLM-L6-v2) by default since it is perfectly CPU-optimized
# and very fast, fulfilling the hardware constraints without complicated Ollama emb setup.
sentence_transformer_ef = embedding_functions.DefaultEmbeddingFunction()

def get_collection():
    return client.get_or_create_collection(
        name="transport_context", 
        embedding_function=sentence_transformer_ef
    )

def add_documents(documents: list[str], metadatas: list[dict], ids: list[str]):
    """Add context documents to the vector store"""
    collection = get_collection()
    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )

def query_chroma(query_text: str, n_results: int = 3):
    """Query the vector store for semantic context"""
    collection = get_collection()
    if collection.count() == 0:
        return []

    results = collection.query(
        query_texts=[query_text],
        n_results=n_results
    )
    
    # Extract documents from results
    documents = results.get("documents", [[]])[0]
    return documents
