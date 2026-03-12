# app/rag.py

from fastapi import APIRouter
from pydantic import BaseModel
from llama_index.core import VectorStoreIndex
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
import chromadb

router = APIRouter()

from dotenv import load_dotenv
import os

load_dotenv()

class QueryRequest(BaseModel):
    question: str

@router.post("/query")
def query_rag(request: QueryRequest):

    embed_model = OpenAIEmbedding(model="text-embedding-3-small")

    #chroma_client = chromadb.Client()
    chroma_client = chromadb.Client(
        chromadb.config.Settings(
            persist_directory="./chroma_db",
            is_persistent=True
        )
    )
    collection = chroma_client.get_or_create_collection("rag_collection")
    vector_store = ChromaVectorStore(chroma_collection=collection)

    print("Collection count:", collection.count())

    index = VectorStoreIndex.from_vector_store(
        vector_store=vector_store,
        embed_model=embed_model
    )

    query_engine = index.as_query_engine(similarity_top_k=3)

    response = query_engine.query(request.question)

    return {
        "answer": str(response),
        "source_nodes": [
            node.node.text for node in response.source_nodes
        ]
    }