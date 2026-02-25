from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
from sentence_transformers import SentenceTransformer
from config import QDRANT_COLLECTION, EMBEDDING_MODEL
import uuid

# Initialize embedding model
model = SentenceTransformer(EMBEDDING_MODEL)

# Initialize Qdrant in-memory
client = QdrantClient(path="qdrant_storage")

def initialize_collection():
    client.recreate_collection(
        collection_name=QDRANT_COLLECTION,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE,
        ),
    )


def store_memory(text, payload):
    embedding = model.encode(text).tolist()

    point = PointStruct(
        id=str(uuid.uuid4()),
        vector=embedding,
        payload=payload,
    )

    client.upsert(
        collection_name=QDRANT_COLLECTION,
        points=[point],
    )


def search_memory(query, top_k=3):
    query_vector = model.encode(query).tolist()

    results = client.query_points(
        collection_name=QDRANT_COLLECTION,
        query=query_vector,
        limit=top_k,
    )

    return results.points

from qdrant_client.models import Filter, FieldCondition, MatchValue


def search_memory_with_filter(query, filter_dict=None, top_k=5):

    query_vector = model.encode(query).tolist()

    qdrant_filter = None

    if filter_dict:
        conditions = [
            FieldCondition(
                key=key,
                match=MatchValue(value=value)
            )
            for key, value in filter_dict.items()
        ]

        qdrant_filter = Filter(
            must=conditions
        )

    results = client.query_points(
        collection_name=QDRANT_COLLECTION,
        query=query_vector,
        query_filter=qdrant_filter,
        limit=top_k,
    )

    return results.points