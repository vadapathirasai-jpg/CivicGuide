"""
Qdrant ingestion script.
Reads final chunk+embedding JSON files and upserts them into the local Qdrant collection.
Run once to populate the vector database.
"""
import os
import json
import uuid
import hashlib
from pathlib import Path
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct

COLLECTION_NAME = "kovai_civicguide"
VECTOR_SIZE = 384
EMBEDDING_DIR = Path("backend/data/embeddings")
QDRANT_LOCAL_PATH = Path("backend/data/qdrant_local")

EMBEDDING_FILES = [
    "TNCDBR_2019_embeddings_v2.json",
    "Tamil_Nadu_Town_and_Country_Planning_Act_1971_embeddings_v2.json",
    "Tamil_Nadu_Urban_Local_Bodies_Act_1998_embeddings_v2.json",
    "Tamil_Nadu_Urban_Local_Bodies_Rules_2023_embeddings_v2.json",
]


def deterministic_uuid(chunk_id: str) -> str:
    return str(uuid.UUID(hashlib.md5(chunk_id.encode()).hexdigest()))


def ingest():
    client = QdrantClient(path=str(QDRANT_LOCAL_PATH))

    # Create collection if it doesn't exist
    existing = [c.name for c in client.get_collections().collections]
    if COLLECTION_NAME not in existing:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=VECTOR_SIZE, distance=Distance.COSINE),
        )
        print(f"Created collection: {COLLECTION_NAME}")
    else:
        print(f"Collection already exists: {COLLECTION_NAME}")

    total_upserted = 0
    for fname in EMBEDDING_FILES:
        fpath = EMBEDDING_DIR / fname
        if not fpath.exists():
            print(f"  [SKIP] {fname} not found")
            continue

        with open(fpath, "r", encoding="utf-8") as f:
            records = json.load(f)

        points = []
        for rec in records:
            chunk_id = rec.get("chunk_id", "")
            vector = rec.get("embedding", [])
            if not vector or len(vector) != VECTOR_SIZE:
                continue

            payload = {k: v for k, v in rec.items() if k != "embedding"}
            uid = deterministic_uuid(chunk_id)
            points.append(PointStruct(id=uid, vector=vector, payload=payload))

        if points:
            client.upsert(collection_name=COLLECTION_NAME, points=points)
            print(f"  Upserted {len(points)} points from {fname}")
            total_upserted += len(points)

    print(f"\nTotal upserted: {total_upserted} points into '{COLLECTION_NAME}'")


if __name__ == "__main__":
    ingest()
