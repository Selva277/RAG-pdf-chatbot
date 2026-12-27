
import chromadb
from typing import List
from backend.rag.embeder import client


# Initialize persistent ChromaDB client
chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)


def store_in_chroma(
    chunks: List[str],
    embeddings: List[List[float]],
    namespace: str = "default_docs"
):
    """Stores text chunks and their embeddings in ChromaDB."""

    collection = chroma_client.get_or_create_collection(
        name=namespace,
        metadata={"hnsw:space": "cosine"}
    )

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match")

    ids = [f"chunk_{i}" for i in range(len(chunks))]
    metadatas = [{"chunk_index": i} for i in range(len(chunks))]

    # Store in batches of 100
    batch_size = 100

    for i in range(0, len(chunks), batch_size):
        collection.upsert(
            ids=ids[i:i + batch_size],
            embeddings=embeddings[i:i + batch_size],
            documents=chunks[i:i + batch_size],
            metadatas=metadatas[i:i + batch_size]
        )

    print(f"Successfully stored {len(chunks)} chunks!")

def search_in_chroma(query_embedding: List[float], namespace: str = "default_docs", top_k: int = 10):
    """Searches for the most similar chunks in ChromaDB based on the query embedding."""

    collection = chroma_client.get_or_create_collection(
        name=namespace,
        metadata={"hnsw:space": "cosine"}
    )

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results

def embed_user_query(query: str, embedding_model: str = "gemini-embedding-2") -> List[float]:
    """Embeds a user query using the specified embedding model."""

    response = client.models.embed_content(
        model=embedding_model,
        contents=query,
    )
    return response.embeddings[0].values