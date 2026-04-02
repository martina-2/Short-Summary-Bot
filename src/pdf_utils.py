import os
import pytesseract
from pdf2image import convert_from_bytes

try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader

TESSERACT_PATH = r"C:\Users\Momkn\Downloads\tesseract-ocr-w64-setup-5.5.0.20241111\tesseract.exe"
POPPLER_PATH   = r"C:\Users\Momkn\Downloads\poppler\Library\bin"

if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


def read_pdf_text(file):
    try:
        file.seek(0)
        reader = PdfReader(file)
        print(f"[read_pdf_text] Pages: {len(reader.pages)}")
        text = ""
        for i, page in enumerate(reader.pages):
            extracted = page.extract_text()
            print(f"[read_pdf_text] Page {i+1}: {len(extracted) if extracted else 0} chars")
            if extracted:
                text += extracted
        print(f"[read_pdf_text] Total: {len(text)} chars")
        return text.strip()
    except Exception as e:
        print(f"[read_pdf_text] Error: {e}")
        return ""


def read_pdf_images(file):
    try:
        file.seek(0)
        pdf_bytes = file.read()
        kwargs = {"dpi": 300}
        if os.path.exists(POPPLER_PATH):
            kwargs["poppler_path"] = POPPLER_PATH
        images = convert_from_bytes(pdf_bytes, **kwargs)
        text = ""
        for img in images:
            text += pytesseract.image_to_string(img, lang='ara+eng')
        print(f"[read_pdf_images] OCR Total: {len(text)} chars")
        return text.strip()
    except Exception as e:
        print(f"[read_pdf_images] OCR Error: {e}")
        return f"OCR error: {str(e)}"