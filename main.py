import logging
from fastapi import FastAPI, UploadFile, File
from modules.document_ingestion import ingest_report
from modules.memory import initialize_collection
from modules.memory import search_memory_with_filter
from modules.llm_engine import synthesize_earnings
import shutil
import os

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Financial Research Agent")


@app.on_event("startup")
def startup_event():
    initialize_collection()


@app.get("/")
def root():
    return {"status": "Research Agent Running"}


@app.post("/ingest-report")
async def upload_report(company: str, file: UploadFile = File(...)):

    os.makedirs("uploads", exist_ok=True)
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = ingest_report(file_path, company)

    return result

from pydantic import BaseModel


class QueryRequest(BaseModel):
    company: str
    question: str


@app.post("/query-report")
def query_report(request: QueryRequest):

    results = search_memory_with_filter(
        query=request.question,
        filter_dict={"company": request.company}
    )

    response_chunks = []

    for r in results:
        response_chunks.append({
            "score": r.score,
            "payload": r.payload
        })

    return {
        "question": request.question,
        "matches_found": len(results),
        "results": response_chunks
    }

@app.post("/reset-memory")
def reset_memory():
    initialize_collection()
    return {"status": "collection reset"}
    
@app.post("/synthesize-earnings")   
def synthesize_report(request: QueryRequest):

    results = search_memory_with_filter(
        query=request.question,
        filter_dict={"company": request.company},
        top_k=8
    )

    chunks = [
        r.payload.get("text")
        for r in results
        if r.payload.get("text")
    ]

    if not chunks:
        return {"error": "No relevant transcript content found."}

    synthesis = synthesize_earnings(
        company=request.company,
        retrieved_chunks=chunks,
        mode="quick"
    )

    return {
        "company": request.company,
        "analysis": synthesis
    }