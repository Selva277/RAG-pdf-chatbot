
from backend.rag.vectordb_store import (
    embed_user_query,
    search_in_chroma
)
from backend.rag.llm import query_llm_with_context


def process_user_query(query: str):

    # 1. Convert user question into embedding
    query_vector = embed_user_query(query)

    # 2. Retrieve matching chunks
    matched_chunks = search_in_chroma(query_vector)

    # 3. Extract documents from ChromaDB results
    documents = matched_chunks["documents"][0]
    
    

    # 4. Convert retrieved chunks into context string
    context = "\n\n".join(documents)

    # 5. Generate answer
    generated_response = query_llm_with_context(
        query,
        context
    )

    # 6. Return answer and sources
    sources = []

    for i, document in enumerate(documents):
        sources.append({
            "chunk_id": matched_chunks["ids"][0][i],
            "content": document
        })

    return {
        "answer": generated_response,
        "sources": sources
    }
