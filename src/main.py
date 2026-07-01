from fastapi import FastAPI, UploadFile, File
from src.models import SummaryRequest, SummaryResponse
from src.memory import Memory
from src.guardrails import validate_input
from src.llm_client import summarize_chunk
from src.pdf_utils import read_pdf_text, read_pdf_images

app = FastAPI(title="AI Summarizer Bot API")
memory = Memory()

def split_text(text, max_length=800):
    return [text[i:i+max_length] for i in range(0, len(text), max_length)]

@app.get("/")
def home():
    return {"message": "API is working", "status": "Ready"}

@app.post("/summarize", response_model=SummaryResponse)
def summarize(request: SummaryRequest):
    is_safe, message = validate_input(request.text)
    if not is_safe:
        return SummaryResponse(summary=message, chunks=0, language="unknown", text_length=0)
    text = request.text
    memory.add(text)
    chunks = split_text(text)
    summaries = [summarize_chunk(chunk) for chunk in chunks]
    final_text = " ".join(summaries)
    final_summary = summarize_chunk(final_text)
    return SummaryResponse(
        summary=final_summary,
        chunks=len(chunks),
        language="auto",
        text_length=len(text)
    )

@app.post("/summarize-pdf", response_model=SummaryResponse)
async def summarize_pdf(file: UploadFile = File(...)):
    text = read_pdf_text(file.file)

    if not text.strip():
        file.file.seek(0)
        text = read_pdf_images(file.file)

    text_length = len(text)

    is_safe, message = validate_input(text)
    if not is_safe:
        return SummaryResponse(summary=message, chunks=0, language="unknown", text_length=0)

    if not text.strip():
        return SummaryResponse(
            summary="Error: could not extract text from PDF",
            chunks=0,
            language="none",
            text_length=0
        )

    memory.add(text)
    chunks = split_text(text)
    summaries = [summarize_chunk(chunk) for chunk in chunks]
    final_text = " ".join(summaries)
    final_summary = summarize_chunk(final_text)

    return SummaryResponse(
        summary=final_summary,
        chunks=len(chunks),
        language="auto",
        text_length=text_length
    )