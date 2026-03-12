import streamlit as st
import requests

st.title("RAG Application")

# Upload Section
uploaded_file = st.file_uploader("Upload Document")

if st.button("Ingest"):
    files = {"file": uploaded_file.getvalue()}
    response = requests.post(
        "http://localhost:8000/ingestion/ingest",
        files={"file": uploaded_file}
    )
    st.success(response.json())

# Query Section
question = st.text_input("Ask a question")

if st.button("Ask"):
    response = requests.post(
        "http://localhost:8000/rag/query",
        json={"question": question}
    )
    result = response.json()

    st.write("### Answer")
    st.write(result["answer"])

    st.write("### Sources")
    for src in result["source_nodes"]:
        st.write(src)