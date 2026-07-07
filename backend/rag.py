import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from vector_store import load_vector_store

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.3
)

def ask_question(question):
    print("===== ASK QUESTION STARTED =====")

    print("1. Loading vector store...")
    vector_store = load_vector_store()

    print("2. Searching similar documents...")
    docs = vector_store.similarity_search(question, k=3)

    print("Found", len(docs), "documents")

    print("3. Creating context...")
    context = "\n\n".join([doc.page_content for doc in docs])

    print("4. Calling Gemini...")

    prompt = f"""
You are a helpful assistant.

Answer ONLY using the context below.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    print("5. Gemini responded!")

    return response.content