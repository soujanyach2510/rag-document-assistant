# app/ingestion.py

from fastapi import APIRouter, UploadFile, File
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
import chromadb
from llama_index.core import StorageContext
import os

router = APIRouter()

from dotenv import load_dotenv
import os

load_dotenv()

@router.post("/ingest")
async def ingest_documents(file: UploadFile = File(...)):


    UPLOAD_DIR = "uploads"

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_location = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_location, "wb") as f:
        f.write(await file.read())

    # Load document
    documents = SimpleDirectoryReader(input_files=[file_location]).load_data()


    print("Loaded documents:", len(documents))

    for doc in documents:
        print("Doc length:", len(doc.text))

    # Embedding model
    embed_model = OpenAIEmbedding(model="text-embedding-3-small")

    # Chroma DB
    #chroma_client = chromadb.Client()
    chroma_client = chromadb.Client(
    chromadb.config.Settings(
        persist_directory="./chroma_db",
        is_persistent=True
    )
)
    collection = chroma_client.get_or_create_collection("rag_collection")

    vector_store = ChromaVectorStore(chroma_collection=collection)

    storage_context = StorageContext.from_defaults(
    vector_store=vector_store
)

    # Create index
    index = VectorStoreIndex.from_documents(
        documents,
        embed_model=embed_model,
        storage_context=storage_context
    )

    print("Collection count after ingestion:", collection.count())
    print("Collection count:", collection.count())
    print("Sample IDs:", collection.get()["ids"])

    return {"status": "Ingestion completed"}