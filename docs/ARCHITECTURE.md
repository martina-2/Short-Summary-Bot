#  System Architecture

## Overview

This project is an AI-powered assistant that summarizes text and PDF documents.

---

##  System Flow

User → Streamlit UI → FastAPI Backend → LLM (Groq) → Response

---

##  Components

### 1. Frontend (Streamlit)
- User inputs text or uploads PDF
- Sends request to backend

### 2. Backend (FastAPI)
- Receives request
- Validates input (Guardrails)
- Splits text into chunks
- Sends chunks to LLM

### 3. LLM (Groq API)
- Processes each chunk
- Returns summarized text

### 4. Memory
- Stores previous inputs

---

##  Processing Steps

1. Input validation
2. Text extraction (PDF or text)
3. Chunking
4. Summarization
5. Final summary generation

---

##  Key Design Decisions

- Used chunking to handle large inputs
- Added retry logic for reliability
- Applied guardrails for safety
- Used structured output for consistency