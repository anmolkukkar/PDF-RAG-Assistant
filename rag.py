import os
import tempfile
import google.generativeai as genai
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
print("API KEY:", GOOGLE_API_KEY)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found")


genai.configure(api_key=GOOGLE_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embedding
)

def ask_rag(question, k=3):
    # ── CHANGE 1: MMR search instead of similarity_search
    # fetch_k=k*4 pulls more candidates; MMR then picks k diverse ones
    # → prevents returning the same passage multiple times
    docs = vector_db.max_marginal_relevance_search(
        question,
        k=k,
        fetch_k=k * 4
    )

    # ── CHANGE 2: Deduplicate by content fingerprint (safety net)
    seen, unique_docs = set(), []
    for doc in docs:
        key = doc.page_content.strip()[:200]
        if key not in seen:
            seen.add(key)
            unique_docs.append(doc)

    context = "\n\n".join([doc.page_content for doc in unique_docs])

    prompt = f"""
You are an AI assistant.
Answer ONLY from the provided context.
If the answer is not available,
say "I couldn't find this information in the uploaded document."

Context:
{context}

Question:
{question}

Answer:
"""

    response = model.generate_content(prompt)
    chunks = [doc.page_content for doc in unique_docs]
    return response.text, chunks


# ── Helper: add a new PDF to the vector DB ──────────────────────────────────
def add_pdf_to_db(pdf_bytes: bytes, filename: str = "upload.pdf") -> int:
    """Process PDF bytes, chunk, embed, and add to ChromaDB. Returns chunk count."""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
        f.write(pdf_bytes)
        tmp_path = f.name
    try:
        loader = PyPDFLoader(tmp_path)
        docs   = loader.load()
        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks   = splitter.split_documents(docs)
        vector_db.add_documents(chunks)
        return len(chunks)
    finally:
        os.unlink(tmp_path)


# ── Helper: get total chunk count from ChromaDB ──────────────────────────────
def get_chunk_count() -> int:
    """Return total number of chunks currently stored in the vector DB."""
    try:
        return vector_db._collection.count()
    except Exception:
        return 0


# ── Helper: auto-generate 3 questions from the knowledge base ────────────────
def generate_questions_from_db() -> list[str]:
    """Use Gemini to produce 3 relevant questions from the indexed documents."""
    sample_docs = vector_db.similarity_search("main topic summary", k=5)
    if not sample_docs:
        return []
    context = "\n\n".join(d.page_content for d in sample_docs)
    prompt = f"""Based on the document content below, write exactly 3 short, specific questions
a reader would naturally ask. Return ONLY the 3 questions, one per line, no numbering,
no extra text, no punctuation at the end beyond a question mark.

Content:
{context}

Questions:"""
    response  = model.generate_content(prompt)
    questions = [q.strip() for q in response.text.strip().split("\n") if q.strip()]
    return questions[:3]
