import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from app.services.retrieval import retrieve_chunks

queries = [
    "What documents are required for building approval?",
    "What are the parking requirements for a residential building?",
]

for q in queries:
    print(f"\nQ: {q}")
    chunks = retrieve_chunks(q, top_k=5)
    print(f"   Retrieved: {len(chunks)} chunks")
    for i, c in enumerate(chunks, 1):
        print(f"   [{i}] score={c['score']:.4f} | {c['document_title'][:50]} | rule={c['rule']} | p.{c['page_start']}")
