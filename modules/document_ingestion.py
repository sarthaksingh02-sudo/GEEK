from pypdf import PdfReader
from modules.memory import store_memory
import uuid


def extract_text_from_pdf(file_path):

    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text


def chunk_text(text, chunk_size=800):

    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks


def ingest_report(file_path, company, document_type="earnings_call"):

    text = extract_text_from_pdf(file_path)
    chunks = chunk_text(text)

    for chunk in chunks:
        payload = {
            "company": company,
            "document_type": "earnings_call",
            "text": chunk,
            "source": file_path
        }

        store_memory(chunk, payload)

    return {
        "status": "ingested",
        "company": company,
        "chunks_stored": len(chunks)
    }