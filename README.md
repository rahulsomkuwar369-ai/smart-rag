# 🚀 Smart-RAG

AI-Powered PDF Question Answering System built using LangChain, ChromaDB, Sentence Transformers, and Google Gemini.

---

## 📌 Project Overview

Smart-RAG is a Retrieval-Augmented Generation (RAG) system that enables users to interact with PDF documents using natural language questions.

The system extracts text from PDF files, creates embeddings, stores them in a vector database, performs semantic search, and generates context-aware answers using Large Language Models.

---

## ✨ Features

* PDF Document Processing
* Intelligent Text Chunking
* Vector Embeddings
* ChromaDB Vector Database
* Semantic Search
* Retrieval-Augmented Generation (RAG)
* AI-Powered Question Answering
* Enterprise AI Architecture

---

## 🏗 Architecture

```text
PDF
 ↓
Loader
 ↓
Chunking
 ↓
Embeddings
 ↓
ChromaDB
 ↓
Retriever
 ↓
LLM (Gemini)
 ↓
Answer
```

---

## 🛠 Tech Stack

* Python 3.12
* LangChain
* ChromaDB
* Sentence Transformers
* Hugging Face Embeddings
* PyPDF
* Google Gemini API

---

## 📂 Project Structure

```text
smart-rag/
│
├── app.py
├── chunking.py
├── vector_store.py
├── search.py
├── chat_pdf.py
│
├── data/
│
├── requirements.txt
├── README.md
├── .gitignore
│
└── chroma_db/
```

---

## ⚙️ Installation

Clone Repository

```bash
git clone https://github.com/rahulsomkuwar369-ai/smart-rag.git
```

Move to project folder

```bash
cd smart-rag
```

Create Virtual Environment

```bash
python -m venv myenv
```

Activate Environment

```bash
myenv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

Load PDF

```bash
python app.py
```

Chunk Documents

```bash
python chunking.py
```

Create Vector Database

```bash
python vector_store.py
```

Semantic Search

```bash
python search.py
```

Chat With PDF

```bash
python chat_pdf.py
```

---

## 🎯 Learning Outcomes

* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Semantic Search
* Embedding Models
* LangChain Framework
* LLM Integration
* Enterprise AI Systems

---

## 🔮 Future Enhancements

* Multi-PDF Support
* Streamlit UI
* Source Citations
* Chat History
* Docker Deployment
* Multi-Agent RAG
* Enterprise Knowledge Base

---

## 👨‍💻 Author

Rahul Somkuwar

GitHub: https://github.com/rahulsomkuwar369-ai
