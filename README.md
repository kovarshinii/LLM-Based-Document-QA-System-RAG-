# 📄 LLM-Based Document QA System (RAG)

An end-to-end Retrieval-Augmented Generation (RAG) based Document Question Answering System built using **FastAPI**, **SentenceTransformers**, **FAISS Vector Search**, and **OpenRouter LLM APIs**.

The system allows users to process PDF documents, perform semantic retrieval using embeddings, and generate intelligent contextual answers using Large Language Models.

---

#  Features

* PDF document ingestion
* Semantic text embeddings
* Intelligent text chunking
* FAISS vector similarity search
* LLM-powered answer generation
* FastAPI REST APIs
* Retrieval-Augmented Generation (RAG)
* Modular backend architecture
* Semantic search instead of keyword matching

---

# Architecture Overview

Pipeline Flow:

```text
PDF Upload
   ↓
Text Extraction (PyPDF)
   ↓
Text Chunking
   ↓
Embedding Generation (SentenceTransformers)
   ↓
FAISS Vector Store
   ↓
Semantic Retrieval
   ↓
OpenRouter LLM API
   ↓
Generated Answer
```

---

#  Tech Stack

| Category        | Technologies         |
| --------------- | -------------------- |
| Backend         | FastAPI, Uvicorn     |
| Language        | Python 3             |
| NLP             | SentenceTransformers |
| Vector Database | FAISS                |
| PDF Processing  | PyPDF                |
| LLM APIs        | OpenRouter           |
| ML Libraries    | NumPy                |
| API Testing     | Swagger UI           |

---

# Project Structure

```bash
llm-doc-qa/
│
├── app/
│   ├── main.py
│   │
│   ├── services/
│   │   ├── pdf_service.py
│   │   ├── embedding_service.py
│   │   ├── retrieval_service.py
│   │   └── llm_service.py
│   │
│   ├── routes/
│   ├── models/
│   └── utils/
│
├── uploaded_docs/
├── vector_store/
├── requirements.txt
└── README.md
```

# 📌 API Endpoints

| Endpoint | Method | Description                    |
| -------- | ------ | ------------------------------ |
| `/`      | GET    | Health check                   |
| `/ask`   | GET    | Generate answers from document |

---

# Example Query

```text
What are the KPIs mentioned in the document?
```

---

# Example Workflow

1. User uploads a PDF document
2. Text is extracted from PDF
3. Document is chunked into smaller segments
4. Embeddings are generated using SentenceTransformers
5. FAISS performs semantic similarity search
6. Relevant chunks are retrieved
7. OpenRouter LLM generates contextual answer
8. Final answer returned through FastAPI endpoint

---

# Key Concepts Used

* Retrieval-Augmented Generation (RAG)
* Semantic Search
* Vector Embeddings
* Similarity Search
* FastAPI REST APIs
* LLM Integration
* Modular Backend Design
* NLP Pipelines
* AI Inference Workflow

---

# Future Improvements

* Dynamic PDF upload endpoint
* Multi-document support
* Chat history memory
* Streamlit frontend
* Authentication & Authorization
* Docker containerization
* Cloud deployment
* PostgreSQL metadata storage
* Conversational RAG
* LangChain integration

---

# Learning Outcomes

Through this project, I gained hands-on experience in:

* Building AI-powered backend systems
* FastAPI API development
* Embedding generation pipelines
* Vector databases and semantic retrieval
* LLM API integration
* Retrieval-Augmented Generation (RAG)
* Modular software architecture
* End-to-end NLP workflows

---

# Author

Kovarshini M E

---

