from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
Embedding_MODEL = "gemini-embedding-2"


def embed_chunks(chunks):
    embeddings = []
    for chunk in chunks:
        response = client.models.embed_content(
            model=Embedding_MODEL,
            contents=chunk,
        )
        embeddings.append(response.embeddings[0].values)
    return embeddings
            