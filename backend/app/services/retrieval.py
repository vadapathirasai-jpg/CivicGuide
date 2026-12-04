import os
from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from dotenv import load_dotenv

load_dotenv()  # searches .env upward from cwd automatically

_embedding_model = None
_qdrant_client = None

COLLECTION_NAME = "kovai_civicguide"
QDRANT_LOCAL_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../data/qdrant_local"))
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def get_embedding_model() -> SentenceTransformer:
    global _embedding_model
    if _embedding_model is None:
        _embedding_model = SentenceTransformer(EMBEDDING_MODEL_NAME)
    return _embedding_model


def get_qdrant_client() -> QdrantClient:
    global _qdrant_client
    if _qdrant_client is None:
        qdrant_url = os.getenv("QDRANT_URL", "")
        if qdrant_url:
            _qdrant_client = QdrantClient(url=qdrant_url)
        else:
            _qdrant_client = QdrantClient(path=QDRANT_LOCAL_PATH)
    return _qdrant_client


def retrieve_chunks(query: str, top_k: int = 5) -> List[Dict[str, Any]]:
    """Embed the query and retrieve top-k relevant chunks from Qdrant."""
    model = get_embedding_model()
    query_vector = model.encode(query, convert_to_numpy=True).tolist()

    client = get_qdrant_client()
    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=top_k,
        with_payload=True,
        with_vectors=False,
    )

    chunks = []
    for hit in response.points:
        payload = hit.payload or {}
        chunks.append({
            "chunk_id": payload.get("chunk_id", str(hit.id)),
            "document_title": payload.get("document_title", ""),
            "doc_id": payload.get("doc_id", ""),
            "source_url": payload.get("source_url", ""),
            "content_type": payload.get("content_type", ""),
            "rule": payload.get("rule", ""),
            "section": payload.get("section", ""),
            "form": payload.get("form", ""),
            "part": payload.get("part", ""),
            "context": payload.get("context", ""),
            "page_start": payload.get("page_start"),
            "page_end": payload.get("page_end"),
            "text": payload.get("text", ""),
            "score": hit.score,
        })

    return chunks
