# My Projects

This repository contains two projects built while learning Java, Spring Boot, and Generative AI.

## Project 1: Student Management System

A backend application for managing student records using Spring Boot and Spring Data JPA.

### Technologies Used
- Java
- Spring Boot
- Spring Boot Web
- Spring Data JPA
- Hibernate
- SQL
- REST APIs

### Features
- Add student details.
- Retrieve student records.
- Update student information.
- Delete student records.
- Perform database operations using Spring Data JPA.

---

## Project 2: AI PDF Chatbot (RAG)

An AI-powered application that allows users to upload PDF documents and ask questions about their content using Retrieval-Augmented Generation (RAG).

### Technologies Used
- Python
- LangChain
- ChromaDB
- Google Gemini API
- Streamlit
- PyPDF

### Features
- Upload PDF documents.
- Extract and split PDF text into chunks.
- Generate vector embeddings.
- Store embeddings in ChromaDB.
- Retrieve relevant document content.
- Generate AI-powered answers using Google Gemini.
- Display relevant PDF page references.

### How It Works
1. Upload a PDF document.
2. Extract text using PyPDF.
3. Split text into chunks using LangChain.
4. Generate embeddings using Gemini.
5. Store embeddings in ChromaDB.
6. Retrieve relevant chunks using similarity search.
7. Generate answers using Google Gemini.

### Setup Instructions

1. Install Python 3.11 or 3.12.
2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate it:

   ```bash
   .venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file and add your Gemini API key:

   ```env
   GOOGLE_API_KEY=your_api_key
   ```

   Get an API key: https://aistudio.google.com/app/apikey

6. Run the application:

   ```bash
   python -m streamlit run app.py
   ```

   Alternatively, run `RUN_APP.bat` on Windows.

**Note:** Requires an internet connection and a valid Gemini API key. Supports one active text-based PDF at a time.

---

## Repository Overview

| Project | Main Technologies | Category |
|---|---|---|
| Student Management System | Java, Spring Boot, JPA, Hibernate, SQL | Backend Development |
| AI PDF Chatbot | Python, LangChain, ChromaDB, Gemini | Generative AI |

## Author

Aspiring Software Developer | Java & Spring Boot | Generative AI
