from pathlib import Path
import time

print("Step 1: Imports started...")
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
print("✓ PyPDFLoader imported")

from langchain_text_splitters import RecursiveCharacterTextSplitter
print("✓ Text Splitter imported")
from langchain_huggingface import HuggingFaceEmbeddings
print("✓ HuggingFace imported")
from langchain_chroma import Chroma
print("✓ Chroma imported")

documents = []

print("\nStep 2: Loading PDFs...")

for pdf in Path("data").glob("*.pdf"):
    print(f"Loading {pdf.name}")
    loader = PyPDFLoader(str(pdf))
    documents.extend(loader.load())

print(f"✓ Loaded {len(documents)} pages")

print("\nStep 3: Splitting...")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

print(f"✓ Created {len(chunks)} chunks")

print("\nStep 4: Loading Embedding Model...")

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("✓Step 5 Embedding model loaded")



print("✓ Chroma DB created")
db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    persist_directory="chroma_db"
)

print("✅ Chroma Database Created Successfully!")

