# 📊 Financial Earnings Intelligence Agent

An AI-powered earnings call analysis system that ingests company transcripts, stores semantic memory using vector search, and synthesizes structured equity research summaries using Large Language Models (LLMs).

## 🚀 System Architecture

```text
📄 PDF Transcript
       ↓
✂️ Chunking + Embedding (SentenceTransformers)
       ↓
🗄️ Qdrant Vector Storage (Persistent Local DB)
       ↓
🔍 Semantic Retrieval (Top-K Similar Chunks)
       ↓
🧠 LLM Synthesis (Gemini Integration)
       ↓
📊 Structured JSON Research Output
```

## 🧱 Tech Stack

**Backend**
- Framework: FastAPI
- Server: Uvicorn

**Vector Database**
- Engine: Qdrant (Local Persistent Mode)

**Embeddings**
- Model: `sentence-transformers/all-MiniLM-L6-v2`
- Dimensions: 384-dimensional vectors
- Metric: Cosine similarity

**LLM Layer**
- Model: Google Gemini (via `google.genai` SDK)

**Document Processing**
- PDF ingestion
- Semantic chunking
- Metadata tagging
- Filter-based retrieval

## ✅ Features Implemented

### 1️⃣ Transcript Ingestion
- Upload earnings call PDF
- Automatic chunking & embedding generation
- Persistent vector storage
- Company-level metadata tagging

**Endpoint:**
```http
POST /ingest-report?company=TCS
```

**Example Response:**
```json
{
  "status": "ingested",
  "company": "TCS",
  "chunks_stored": 70
}
```

### 2️⃣ Semantic Retrieval
- Query-based vector search
- Top-K similar chunks
- Optional metadata filtering

**Example Query:**
`"What risks were discussed in the earnings call?"`

**Example Response:**
```json
{
  "matches_found": 5,
  "results": [
    "...retrieved text chunk 1...",
    "...retrieved text chunk 2..."
  ]
}
```

### 3️⃣ LLM-Based Research Synthesis
Generates structured equity research summaries from retrieved transcript chunks.
- Quick Mode: < 30s target
- Deep Mode: < 3min target

**Structured Output Format:**
```json
{
  "operational_risks": [],
  "macroeconomic_risks": [],
  "margin_commentary": "",
  "growth_drivers": [],
  "management_tone": "",
  "forward_guidance_direction": "",
  "overall_assessment": ""
}
```

## 🧠 Memory Design
- **Vector store:** Qdrant (disk-backed)
- **Storage path:** `qdrant_storage/`
- **Embedding size:** 384
- **Distance metric:** Cosine
- **Persistence:** Memory persists across sessions

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment

```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```
*Core packages: fastapi, uvicorn, sentence-transformers, qdrant-client, google-genai, python-dotenv*

### 3️⃣ Configure Environment Variables

Create a `.env` file in the project root:
```ini
GEMINI_API_KEY=your_api_key_here
```

Load it in your application:
```python
from dotenv import load_dotenv
load_dotenv()
```

### 4️⃣ Run the Server

```bash
uvicorn main:app --reload
```

Open your browser and navigate to the interactive API docs:
👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## 📌 Current Limitations
- Gemini model compatibility still being stabilized
- No re-ranking layer
- No multi-company isolation yet
- No caching layer
- No async batching for embeddings
- No advanced query decomposition

## 🎯 Roadmap

### Phase 1 – Stabilization
- [ ] Finalize Gemini model integration
- [ ] Add structured error handling
- [ ] Add model fallback support
- [ ] Improve logging

### Phase 2 – Intelligence Layer
- [ ] Re-ranking module
- [ ] Risk-specific retrieval prompts
- [ ] Multi-query decomposition
- [ ] Margin extraction module
- [ ] Management tone classifier

### Phase 3 – Production Hardening
- [ ] Latency optimization
- [ ] Async embedding batching
- [ ] Rate-limit handling
- [ ] Schema validation
- [ ] Company-level memory isolation

### Phase 4 – Advanced Capabilities
- [ ] Multi-quarter comparison
- [ ] Risk delta analysis
- [ ] Sentiment scoring
- [ ] PDF report export
- [ ] Analyst-style dashboard

## 🧪 Example Workflow
1. Upload Q1 earnings transcript
2. Query key risk themes
3. Retrieve relevant chunks
4. Generate structured research summary
5. Store insights for future session memory

## 🔒 Security
- API keys stored via environment variables (no hardcoded credentials)
- Local-only vector storage
- No external storage of transcripts

## 👨‍💻 Author
**Sarthak Singh**  
B.Tech CSE (AI & ML)  
Financial AI Research Enthusiast

## 📄 License
MIT License (or update as applicable)
