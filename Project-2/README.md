# AI PDF Chatbot (RAG)

A Streamlit web app that lets a user upload one PDF, index its content in ChromaDB, and ask questions answered by Google Gemini using Retrieval-Augmented Generation (RAG).

## Tech stack

- Python 3.11 or 3.12
- Streamlit (web interface)
- LangChain (RAG orchestration and text splitting)
- PyPDF (PDF text extraction)
- Google Gemini (embeddings and chat model)
- ChromaDB (local vector database)

## Quick start — Windows + VS Code

### 1. Install Python

Install Python 3.11 or 3.12 (64-bit) from https://www.python.org/downloads/.
Enable **Add Python to PATH** during installation.

### 2. Open this folder in VS Code

In VS Code, choose **File → Open Folder** and select `ai-pdf-chatbot-vscode`.

### 3. Run first-time setup

Double-click `SETUP.bat` in File Explorer. It creates `.venv`, installs dependencies, and creates `.env` from `.env.example`.

You can also run the commands manually in the VS Code terminal:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

If PowerShell blocks environment activation, you can skip activation and use `.venv\Scripts\python.exe` directly, or run the `.bat` files.

### 4. Add your Gemini API key

Create a key at https://aistudio.google.com/app/apikey.
Open `.env` in VS Code and set:

```env
GOOGLE_API_KEY=your_actual_api_key
```

Do not share this key or commit `.env` to GitHub. API access may be subject to quotas and pricing. Follow Google's account eligibility and usage terms.

### 5. Start the app

Double-click `RUN_APP.bat`, or in the VS Code terminal run:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local URL Streamlit prints (normally http://localhost:8501).

## How to use

1. Upload a text-based PDF in the left sidebar.
2. Click **Process PDF**.
3. Wait for the document to be indexed.
4. Ask questions in the chat input.
5. Check the retrieved page numbers shown below answers.

## RAG workflow

1. **Load:** PyPDF extracts text and page metadata.
2. **Split:** LangChain divides the text into overlapping chunks.
3. **Embed:** Gemini converts chunks into vectors.
4. **Store:** ChromaDB stores vectors and source text locally.
5. **Retrieve:** Similarity search finds chunks relevant to the question.
6. **Generate:** Gemini answers using only the retrieved excerpts.

## Project structure

```text
ai-pdf-chatbot-vscode/
├── .vscode/
│   ├── settings.json
│   └── tasks.json
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── SETUP.bat
├── RUN_APP.bat
└── README.md
```

## Notes and limitations

- One PDF is active at a time. Processing another PDF replaces the previous vector index.
- Scanned/image-only PDFs are not supported in this starter version; OCR is not included.
- The first indexing and question-answering requests need internet access and a working Gemini API key.
- The local Chroma database and uploaded PDFs are stored under `data/`, which is excluded from Git.
- Answers depend on retrieval quality. Verify important information against the original PDF.
- Do not upload confidential or sensitive documents.

## Troubleshooting

**Python not found:** Install Python 3.11/3.12 and enable Add Python to PATH, then restart VS Code.

**Package installation fails:** Run `SETUP.bat` again, or run `.venv\Scripts\python.exe -m pip install -r requirements.txt`.

**API key missing:** Confirm `.env` exists beside `app.py` and contains `GOOGLE_API_KEY=...`. The filename must not be `.env.txt`.

**Quota/model error:** Check Google AI Studio for API key status, model availability, account eligibility, and current quota.

**Port 8501 is busy:** Run `.\.venv\Scripts\python.exe -m streamlit run app.py --server.port 8502`.

## GitHub

Commit the source files and README. Do not commit `.env`, `.venv`, `data/`, or private PDFs.
