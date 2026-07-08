# ✦ RAG GPT

<p align="center">
  <img src="assets/home.png" width="100%">
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green)
![Gemini](https://img.shields.io/badge/Gemini-2.5%20Flash-blueviolet)
![ChromaDB](https://img.shields.io/badge/VectorDB-ChromaDB-orange)
![License](https://img.shields.io/badge/License-MIT-success)

</p>

A modern **Retrieval-Augmented Generation (RAG)** application that allows users to upload PDF documents and ask natural language questions.

Instead of relying solely on an LLM's pre-trained knowledge, the application retrieves the most relevant document chunks from a **ChromaDB vector database** and generates grounded, context-aware responses using **Gemini 2.5 Flash**.

---

# 🚀 Features

- 📄 Upload one or multiple PDF documents
- 🤖 AI-powered Question Answering using Gemini 2.5 Flash
- 🔍 MMR-based Semantic Retrieval
- 🧠 HuggingFace Embeddings (all-MiniLM-L6-v2)
- 🗂 ChromaDB Vector Database
- 📚 View Retrieved Source Chunks
- 🎯 Adjustable Top-K Retrieval
- 🌡 Adjustable Temperature
- ⚡ Dynamic PDF Indexing
- 💬 Interactive Chat Interface
- 🎨 Modern Glassmorphism UI
- ⚡ Fast Response Generation

---

# 🏗 Architecture

```text
                PDF Upload
                     │
                     ▼
              PyPDFLoader
                     │
                     ▼
      Recursive Text Splitter
                     │
                     ▼
     HuggingFace Embeddings
                     │
                     ▼
               ChromaDB
                     │
                     ▼
      MMR Semantic Retrieval
                     │
                     ▼
         Gemini 2.5 Flash
                     │
                     ▼
 Grounded Answer + Source Chunks
```

---

# 🛠 Tech Stack

| Category | Technology |
|-----------|------------|
| Frontend | Streamlit |
| LLM | Gemini 2.5 Flash |
| Framework | LangChain |
| Vector Database | ChromaDB |
| Embedding Model | all-MiniLM-L6-v2 |
| Document Loader | PyPDFLoader |
| Text Splitter | RecursiveCharacterTextSplitter |
| Language | Python |

---

# 📂 Project Structure

```text
RAG-GPT/
│
├── app.py
├── rag.py
├── create_db.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── assets/
│   ├── home.png
│   ├── answer.png
│
├── data/
│
└── chroma_db/
```

---

# ⚙ Installation

### Clone Repository

```bash
git clone https://github.com/anmolkukkar/RAG-GPT.git

cd RAG-GPT
```

### Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create Environment Variable

Create a `.env` file.

```env
GOOGLE_API_KEY=your_api_key_here
```

### Create Vector Database

```bash
python create_db.py
```

### Run the Application

```bash
streamlit run app.py
```

---

# 🧩 How It Works

1. Upload PDF documents.
2. Documents are split into chunks.
3. Chunks are converted into embeddings.
4. Embeddings are stored in ChromaDB.
5. User asks a question.
6. MMR retrieves the most relevant chunks.
7. Retrieved context is passed to Gemini 2.5 Flash.
8. Gemini generates a grounded response.
9. Source chunks are displayed for transparency.

---

# 🎯 Why RAG?

Large Language Models sometimes generate answers that sound convincing but are factually incorrect.

Retrieval-Augmented Generation (RAG) improves reliability by retrieving relevant information from trusted documents before generating a response.

### Benefits

- ✅ Reduced Hallucinations
- ✅ Grounded Responses
- ✅ Better Accuracy
- ✅ Explainable Answers
- ✅ Domain-Specific Knowledge

---

# 📸 Screenshots

## Home Page

![Home](assets/home.png)

---

## Question Answering

![Answer](assets/answer.png)

---

# 📊 Results

- ✅ Reduced hallucinations using Retrieval-Augmented Generation
- ✅ MMR-based semantic retrieval
- ✅ Source chunk transparency
- ✅ Dynamic PDF uploads
- ✅ Adjustable Top-K Retrieval
- ✅ Interactive Streamlit UI

---

# 🚀 Roadmap

- [ ] Hybrid Search (BM25 + Dense Retrieval)
- [ ] OCR Support
- [ ] Conversation Memory
- [ ] Page Number Citations
- [ ] Authentication
- [ ] Docker Support
- [ ] AWS Deployment

---

# 📦 Dependencies

- Streamlit
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Google Generative AI
- PyPDF
- Python Dotenv
- Torch

---

# 👨‍💻 Author

**Anmol Kukkar**

🔗 LinkedIn  
https://www.linkedin.com/in/anmolkukkar

💻 GitHub  
https://github.com/anmolkukkar

---

## ⭐ If you found this project useful, consider giving it a Star!