from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("data/sample.pdf")

docs = loader.load()

print("=" * 50)
print("TOTAL PAGES:", len(docs))
print("=" * 50)

print(docs[0].page_content[:1000])