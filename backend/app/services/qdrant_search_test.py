import os
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

def test_search():
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    try:
        client = QdrantClient(url="http://localhost:6333", timeout=2)
        client.get_collections()
    except Exception:
        client = QdrantClient(path=os.path.join(base_dir, 'data', 'qdrant_local'))
        
    collection_name = "kovai_civicguide"
    
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    model = SentenceTransformer(model_name)
    
    query = "What documents are required for building approval?"
    query_vector = model.encode(query, convert_to_numpy=True).tolist()
    
    results = client.query_points(
        collection_name=collection_name,
        query=query_vector,
        limit=5
    ).points
    
    print("TOP 5 RETRIEVAL RESULTS\n")
    for idx, res in enumerate(results):
        payload = res.payload
        section = payload.get("rule") or payload.get("section") or payload.get("form") or payload.get("part")
        
        print(f"Rank: {idx + 1}")
        print(f"Score: {res.score:.4f}")
        print(f"Document: {payload.get('document_title')}")
        print(f"Content Type: {payload.get('content_type')}")
        print(f"Section/Rule: {section}")
        print(f"Page: {payload.get('page_start')}")
        print(f"Chunk ID: {payload.get('chunk_id')}")
        
        text = payload.get('text', '')
        preview = text[:150].replace('\n', ' ') + '...' if len(text) > 150 else text.replace('\n', ' ')
        print(f"Text: {preview}\n")

if __name__ == "__main__":
    test_search()