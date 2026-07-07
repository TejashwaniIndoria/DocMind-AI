from langchain_community.embeddings import HuggingFaceEmbeddings

# Load the model only once
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def get_embeddings():
    return embeddings