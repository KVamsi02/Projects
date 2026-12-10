import os
import shutil
import uuid
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

APP_TITLE = "AI PDF Chatbot"
DB_DIR = Path("data/chroma_db")
UPLOAD_DIR = Path("data/uploads")
COLLECTION_NAME = "pdf_knowledge_base"

st.set_page_config(page_title=APP_TITLE, page_icon="📚", layout="wide")



def create_services():
    api_key = os.getenv("GOOGLE_API_KEY", "").strip()

    if not api_key or api_key == "paste_your_api_key_here":
        return None, None

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=api_key,
    )

    chat_model = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        temperature=0.2,
    )

    return embeddings, chat_model



def index_pdf(uploaded_file, embeddings):
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    DB_DIR.parent.mkdir(parents=True, exist_ok=True)
    saved_path = UPLOAD_DIR / f"{uuid.uuid4().hex}_{Path(uploaded_file.name).name}"
    saved_path.write_bytes(uploaded_file.getvalue())

    pages = PyPDFLoader(str(saved_path)).load()
    if not pages or not any(page.page_content.strip() for page in pages):
        raise ValueError(
            "No selectable text was found. This starter project supports text-based PDFs, "
            "not scanned/image-only PDFs."
        )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        add_start_index=True,
    )
    chunks = splitter.split_documents(pages)
    if not chunks:
        raise ValueError("The PDF did not produce any searchable text chunks.")

    # This starter project intentionally keeps one active PDF at a time.
    if DB_DIR.exists():
        shutil.rmtree(DB_DIR)

    store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=str(DB_DIR),
    )
    return store, len(pages), len(chunks)


def get_answer(question, store, chat_model):
    results = store.similarity_search(question, k=4)
    if not results:
        return "I couldn't find relevant information in the uploaded PDF.", []

    context = []
    page_numbers = []
    for doc in results:
        page = int(doc.metadata.get("page", 0)) + 1
        page_numbers.append(page)
        context.append(f"[PDF page {page}]\n{doc.page_content}")

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are an assistant that answers questions about the user's uploaded PDF.
Answer using only the supplied PDF excerpts. Do not use outside knowledge to fill gaps.
If the excerpts do not contain the answer, say: "I couldn't find that information in the uploaded PDF."
Do not invent details. Be clear and helpful, and refer to PDF page numbers when relevant.""",
        ),
        ("human", "PDF excerpts:\n{context}\n\nUser question: {question}"),
    ])
    chain = prompt | chat_model | StrOutputParser()
    answer = chain.invoke({"context": "\n\n---\n\n".join(context), "question": question})
    return answer, sorted(set(page_numbers))


st.title("📚 AI PDF Chatbot")
st.write("Upload a PDF, let the app index it, and ask questions in natural language.")
st.caption("Retrieval-Augmented Generation (RAG) • LangChain • ChromaDB • Google Gemini")

with st.sidebar:
    st.header("Upload document")
    uploaded_file = st.file_uploader("Choose a PDF", type=["pdf"])
    st.divider()
    st.markdown("**Pipeline**")
    st.markdown("PDF → text extraction → chunks → embeddings → ChromaDB → retrieval → AI answer")
    st.caption("Only one PDF is active at a time. Processing another PDF replaces the current index.")

try:
    embeddings, chat_model = create_services()
except Exception as exc:
    st.error(f"Could not initialize Google AI. Check your API key and internet connection.\n\nDetails: {exc}")
    st.stop()

if embeddings is None:
    st.warning("Google Gemini API key is missing.")
    st.markdown("1. Open the `.env` file in the project folder.\n2. Add your key as shown below.\n3. Save the file and restart the app.")
    st.code("GOOGLE_API_KEY=your_actual_api_key")
    st.link_button("Get a Gemini API key", "https://aistudio.google.com/app/apikey")
    st.stop()

if uploaded_file:
    st.info(f"Selected PDF: **{uploaded_file.name}**")
    if st.button("Process PDF", type="primary", use_container_width=True):
        with st.spinner("Extracting text, creating embeddings and indexing your PDF..."):
            try:
                store, page_count, chunk_count = index_pdf(uploaded_file, embeddings)
                st.session_state["vector_store"] = store
                st.session_state["active_pdf"] = uploaded_file.name
                st.session_state["chat_history"] = []
                st.success(f"Done! Indexed {page_count} pages into {chunk_count} searchable chunks.")
            except Exception as exc:
                st.error(f"Could not process this PDF: {exc}")

if "vector_store" not in st.session_state:
    st.info("Start by uploading a text-based PDF in the sidebar and clicking **Process PDF**.")
    st.stop()

st.success(f"Currently chatting with: {st.session_state.get('active_pdf', 'your PDF')}")

for item in st.session_state.get("chat_history", []):
    with st.chat_message(item["role"]):
        st.markdown(item["content"])
        if item.get("pages"):
            st.caption("Retrieved PDF pages: " + ", ".join(map(str, item["pages"])))

question = st.chat_input("Ask something about your PDF...")
if question:
    st.session_state["chat_history"].append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching your PDF and preparing an answer..."):
            try:
                answer, pages = get_answer(
                    question,
                    st.session_state["vector_store"],
                    chat_model,
                )
                st.markdown(answer)
                if pages:
                    st.caption("Retrieved PDF pages: " + ", ".join(map(str, pages)))
                st.session_state["chat_history"].append(
                    {"role": "assistant", "content": answer, "pages": pages}
                )
            except Exception as exc:
                st.error(f"Answer generation failed: {exc}")
