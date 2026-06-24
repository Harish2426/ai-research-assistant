# 🤖 AI Research Assistant

An Agentic AI-powered Research Assistant built using Python, Google Gemini, ChromaDB, and Sentence Transformers. The assistant can answer general questions, perform mathematical calculations, search the web, and answer questions from PDF documents using Retrieval-Augmented Generation (RAG).

---

## 🚀 Features

- 💬 AI Chat using Google Gemini
- 🧠 Conversation Memory
- 🧮 Calculator Tool
- 🌐 Web Search Tool
- 📄 PDF Reader
- ✂️ Document Chunking
- 🔢 Text Embeddings
- 🗂️ ChromaDB Vector Database
- 🔍 Semantic Search
- 📚 Retrieval-Augmented Generation (RAG)
- 🤖 AI Tool Selector
- 📋 Planner Agent

---

## 🛠️ Tech Stack

- Python
- Google Gemini API
- ChromaDB
- Sentence Transformers
- PyPDF
- python-dotenv
- VS Code

---

## 📁 Project Structure

```text
AI-RESEARCH-ASSISTANT/
│
├── agents/
│   ├── planner.py
│   ├── tool_selector.py
│
├── tools/
│   ├── calculator.py
│   ├── search.py
│   ├── pdf_reader.py
│   ├── chunker.py
│   ├── embeddings.py
│
├── vector_db/
│
├── data/
│   ├── chat_history.json
│   └── documents/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore