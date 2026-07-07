# 🤖 DocMind AI

An AI-powered PDF Document Question Answering System using **Retrieval Augmented Generation (RAG)**.

DocMind AI allows users to upload PDF documents and ask questions about the content. The system retrieves relevant information from the document and generates accurate answers using Generative AI.

---

## ✨ Features

- 📄 Upload PDF documents
- 🔍 Extract and split document text
- 🧠 Generate embeddings for semantic search
- 📚 Store document vectors using FAISS
- 💬 Ask questions about uploaded documents
- 🤖 Generate AI-powered responses using Gemini
- ⚡ Fast document retrieval using RAG architecture

---

## 🏗️ Architecture

```text
User
 |
 | Upload PDF
 ↓
Frontend (HTML, CSS, JavaScript)
 |
 ↓
FastAPI Backend
 |
 ↓
PDF Processing
 |
 ↓
Text Splitting
 |
 ↓
HuggingFace Embeddings
 |
 ↓
FAISS Vector Database
 |
 ↓
Gemini AI
 |
 ↓
Answer Generation
```
---

## 🛠️ Tech Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- FastAPI
- LangChain

### AI & Machine Learning
- Google Gemini API
- HuggingFace Embeddings
- Retrieval Augmented Generation (RAG)

### Vector Database
- FAISS

---

## 📂 Project Structure

```text
DocMind-AI
│
├── backend
│   ├── main.py
│   ├── rag.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── pdf_loader.py
│   └── requirements.txt
│
├── frontend
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── screenshots
│   ├── frontend.png
│   └── working.png
│
└── README.md
```

## 📸 Screenshots

### Frontend Interface

![Frontend](screenshots/frontend.png)

### Working Demo

![Working](screenshots/working.png)

---

## 🚀 How to Run

### Clone Repository

```bash
git clone https://github.com/TejashwaniIndoria/DocMind-AI.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure API Key

Create a `.env` file inside the backend folder:

```env
GOOGLE_API_KEY=your_api_key_here
```

### Run Backend

Navigate to the backend folder:

```bash
cd backend
```

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Open the frontend `index.html` file in your browser.

---

## 🔮 Future Improvements

- Multiple PDF support
- Chat history
- Cloud deployment
- User authentication
- Improved UI animations

---

## 👩‍💻 Author

**Tejashwani Indoria**

GitHub:
https://github.com/TejashwaniIndoria