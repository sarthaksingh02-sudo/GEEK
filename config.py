# config.py

STOCKS = ["TCS.NS", "RELIANCE.NS"]
PERIOD = "6mo"

QDRANT_COLLECTION = "financial_memory"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
from dotenv import load_dotenv
load_dotenv()
