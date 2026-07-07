from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os

from pdf_loader import load_pdf
from text_splitter import split_documents
from vector_store import create_vector_store
from rag import ask_question

app = FastAPI()

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- HOME ----------------
@app.get("/")
def home():
    return {"message": "RAG Backend is running!"}


# ---------------- UPLOAD ----------------
@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    try:
        upload_folder = "uploads"
        os.makedirs(upload_folder, exist_ok=True)

        file_path = os.path.join(upload_folder, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        print("Loading PDF...")

        documents = load_pdf(file_path)

        print("Splitting document...")

        chunks = split_documents(documents)

        print("Creating vector database...")

        create_vector_store(chunks)

        print("Upload completed successfully!")

        return {
            "message": "PDF uploaded successfully!",
            "filename": file.filename,
            "pages": len(documents),
            "chunks": len(chunks)
        }

    except Exception as e:

        print("UPLOAD ERROR:", e)

        return {
            "message": "Upload failed",
            "error": str(e)
        }


# ---------------- REQUEST MODEL ----------------
class QueryRequest(BaseModel):
    query: str


# ---------------- ASK ----------------
@app.post("/ask")
def ask(data: QueryRequest):

    try:

        print("====================================")
        print("Question:", data.query)

        answer = ask_question(data.query)

        print("Answer generated successfully.")
        print("====================================")

        return {
            "query": data.query,
            "answer": answer
        }

    except Exception as e:

        print("====================================")
        print("ASK ERROR:", e)
        print("====================================")

        return {
            "query": data.query,
            "answer": f"❌ Backend Error:\n{str(e)}"
        }