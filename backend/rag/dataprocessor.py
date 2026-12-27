from backend.rag.pdf_reader import read_pdf
from backend.rag.chunker import chunk_pages
from backend.rag.embeder import embed_chunks
from backend.rag.vectordb_store import store_in_chroma  

pdf_path = "./resources/AI.pdf" 

def run(pdf_path: str):
    # Read the PDF file and extract its text
    pages = read_pdf(pdf_path)
    
    
    chunks = chunk_pages(pages, chunk_size=900, chunk_overlap=150)
    
    embeded_chunks = embed_chunks(chunks)
    
    store_in_chroma(chunks, embeded_chunks)
    
    return {
        "message": "PDF processed successfully",
        "total_chunks": len(chunks)
    }
    
if __name__ == "__main__":
    result = run("./resources/AI.pdf")
    print(result)