from backend.api.document_routes import router as document_router
from backend.api.chat_routes import router as chat_router
from fastapi import FastAPI

app = FastAPI(
    title="RAG PDF Chatbot",
    description="Chat with your PDF documents using RAG",
    version="1.0.0"
)

app.include_router(document_router)
app.include_router(chat_router)

@app.get("/")
def home():
    return {
        "message": "RAG PDF Chatbot API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
