from fastapi import FastAPI
from app.ingestion import router as ingestion_router
from app.rag import router as rag_router

app = FastAPI()

app.include_router(ingestion_router, prefix="/ingestion")
app.include_router(rag_router, prefix="/rag")