"""
Quick end-to-end retrieval test.
Run with: python -m backend.app.services.retrieval_test
"""
from backend.app.services.retrieval import retrieve_chunks

TEST_QUERY = "What documents are required for building approval?"

if __name__ == "__main__":
    print(f"Testing retrieval for: '{TEST_QUERY}'\n")
    chunks = retrieve_chunks(TEST_QUERY, top_k=5)
    print(f"OK — Retrieved {len(chunks)} chunks")
    for i, c in enumerate(chunks, 1):
        print(f"  [{i}] {c['document_title']} | rule={c['rule']} | page={c['page_start']} | score={c['score']:.4f}")
