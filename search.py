from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Load Embedding Model
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load Existing Chroma DB
db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embedding
)

query = "What is yfinance?"

results = db.similarity_search(query, k=3)

print("=" * 50)
print("SEARCH RESULTS")
print("=" * 50)

for i, doc in enumerate(results):
    print(f"\nResult {i+1}")
    print(doc.page_content[:500])