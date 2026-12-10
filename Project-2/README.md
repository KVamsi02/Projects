# 📚 AI PDF Chatbot – Retrieval-Augmented Generation (RAG)

An AI-powered PDF chatbot that allows users to upload PDF documents and ask questions about their content using **Retrieval-Augmented Generation (RAG)**.

The application uses LangChain to process documents, ChromaDB to store vector embeddings, and Google Gemini to generate context-aware answers.

## 🚀 Features

- Upload PDF documents through a web interface.
- Extract text from PDF documents.
- Split extracted content into smaller text chunks.
- Generate vector embeddings using Google Gemini.
- Store document embeddings in ChromaDB.
- Retrieve relevant content using similarity search.
- Generate AI-powered answers using Google Gemini.
- Display retrieved PDF page references.
- Interactive chatbot interface using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| LangChain | RAG pipeline and document processing |
| ChromaDB | Vector database |
| Google Gemini API | Embeddings and AI-generated responses |
| PyPDF | PDF text extraction |

## 🏗️ System Architecture

```text
             PDF Upload
                  |
                  v
          PDF Text Extraction
                  |
                  v
           Text Chunking
                  |
                  v
          Gemini Embeddings
                  |
                  v
             ChromaDB
           (Vector Storage)
                  |
                  |
          User Asks Question
                  |
                  v
          Similarity Search
                  |
                  v
        Retrieve Relevant Chunks
                  |
                  v
          Google Gemini LLM
                  |
                  v
           AI Generated Answer
```

## 📂 Project Structure

```text
ai-pdf-chatbot-rag/
│
├── .vscode/
│   ├── settings.json
│   └── tasks.json
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── SETUP.bat
├── RUN_APP.bat
├── README.md
│
└── data/
    ├── chroma_db/
    └── uploads/
```

*The `data/` directory is generated locally when the application processes documents and is excluded from GitHub.*

## ⚙️ Installation and Setup

### 1. Prerequisites

- Python 3.11 or 3.12
- Visual Studio Code
- Internet connection
- Google Gemini API key

### 2. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project:

```bash
cd ai-pdf-chatbot-rag
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure Google Gemini API

Create an API key using Google AI Studio:

https://aistudio.google.com/app/apikey

Create a `.env` file in the project root and add:

```env
GOOGLE_API_KEY=your_actual_google_api_key
```

**Important:** Never upload your `.env` file or expose your API key publicly.

### 6. Run the Application

```bash
python -m streamlit run app.py
```

Alternatively, on Windows, double-click:

```text
RUN_APP.bat
```

Open the local URL displayed in the terminal, normally:

http://localhost:8501

## 💬 How to Use

1. Launch the application.
2. Upload a PDF document using the sidebar.
3. Click **Process PDF**.
4. Wait for document processing and embedding generation.
5. Enter your question in the chatbot.
6. Receive an AI-generated answer based on the uploaded PDF.

## 🧠 Key Concepts Implemented

- Retrieval-Augmented Generation (RAG)
- Large Language Models (LLMs)
- Text Extraction
- Text Chunking
- Vector Embeddings
- Vector Database
- Semantic Similarity Search
- Context-Based Question Answering
- Prompt Engineering

## ⚠️ Current Limitations

- Supports one active PDF at a time.
- Scanned/image-only PDFs are not supported because OCR is not implemented.
- Requires an active internet connection and valid Google Gemini API key.
- Google API usage is subject to applicable quotas and pricing.
- Answers depend on the relevance and quality of retrieved document content.

## 🔮 Future Enhancements

- Support multiple PDF documents.
- Add OCR support for scanned PDFs.
- Add conversation memory.
- Add PDF summarization.
- Improve source citations and retrieval accuracy.
- Add document management functionality.
- Deploy the application to a cloud platform.

## 👨‍💻 Project Purpose

This project was developed as a hands-on learning project to understand and implement Generative AI, Retrieval-Augmented Generation, LangChain, vector databases, embeddings and Large Language Model integration.

---

**Project:** AI PDF Chatbot (RAG)  
**Category:** Generative AI / AI Application Development  
**Status:** Completed – Initial Version
