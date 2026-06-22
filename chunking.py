from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
# Load PDF
loader = PyPDFLoader("data/sample.pdf")
docs = loader.load()

# Chunking
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(docs)

print("=" * 50)
print("TOTAL CHUNKS:", len(chunks))
print("=" * 50)

print("\nFIRST CHUNK:\n")
print(chunks[0].page_content)