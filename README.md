# Rag Document Assistant 
An AI-powered **Retrieval-Augmented Generation (RAG)** system that enables users to upload documents and ask questions about their content.

The system uses **vector embeddings, semantic search, and LLM reasoning** to retrieve relevant document sections and generate accurate answers.

This project demonstrates how modern AI systems combine **vector databases and language models** to build intelligent knowledge assistants.

# Features

- Upload documents (PDF, text files)
- Automatic document ingestion and chunking
- Vector embeddings using OpenAI embeddings
- Semantic search using ChromaDB
- Retrieval-Augmented Generation (RAG)
- Question answering over uploaded documents
- Streamlit UI for easy interaction
- FastAPI backend for scalable architecture


---

# How It Works

### 1 Upload Document

Users upload a document through the Streamlit interface.

The file is sent to the ingestion API endpoint.

---

### 2 Document Processing

The system:

- Reads the document
- Splits it into chunks
- Generates embeddings for each chunk

---

### 3 Vector Storage

Embeddings are stored in **ChromaDB**, enabling fast semantic retrieval.

---

### 4 Ask Questions

Users ask natural language questions.

---

### 5 Retrieval

The system retrieves the **most relevant document chunks** using vector similarity search.

---

### 6 Answer Generation

The retrieved context is passed to the LLM to generate an answer.



