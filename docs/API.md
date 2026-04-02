#  API Documentation

## 🔹 1. Home Endpoint

GET /

Response:
{
  "message": "API is working"
}

---

## 🔹 2. Summarize Text

POST /summarize

### Request:
{
  "text": "your text here"
}

### Response:
{
  "summary": "text summary",
  "chunks": 2,
  "language": "auto"
}

---

## 🔹 3. Summarize PDF

POST /summarize-pdf

### Request:
Upload PDF file

### Response:
{
  "summary": "pdf summary",
  "chunks": 3,
  "language": "auto"
}