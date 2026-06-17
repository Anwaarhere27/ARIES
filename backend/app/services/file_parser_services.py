from fastapi import UploadFile
from pypdf import PdfReader
from docx import Document
import io


async def extract_text_from_file(file: UploadFile) -> str:
    content = await file.read()
    filename = file.filename.lower()

    if filename.endswith(".txt"):
        return content.decode("utf-8", errors="ignore")

    if filename.endswith(".pdf"):
        pdf = PdfReader(io.BytesIO(content))
        text = ""

        for page in pdf.pages:
            text += page.extract_text() or ""

        return text.strip()

    if filename.endswith(".docx"):
        document = Document(io.BytesIO(content))
        text = "\n".join([para.text for para in document.paragraphs])
        return text.strip()

    raise ValueError("Unsupported file type. Please upload PDF, DOCX, or TXT.")