from langchain_community.vectorstores import FAISS
from embeddings import get_embeddings
import os

DB_FAISS_PATH = "faiss_index"


def create_vector_store(chunks):
    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    os.makedirs(DB_FAISS_PATH, exist_ok=True)
    vector_store.save_local(DB_FAISS_PATH)

    return vector_store


def load_vector_store():
    embeddings = get_embeddings()

    vector_store = FAISS.load_local(
        DB_FAISS_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store