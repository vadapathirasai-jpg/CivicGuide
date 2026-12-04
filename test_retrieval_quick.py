from backend.app.services.retrieval import retrieve_chunks

chunks = retrieve_chunks("building approval documents", top_k=3)
print(f"Retrieved {len(chunks)} chunks")
for i, c in enumerate(chunks):
    print(f"  [{i+1}] {c['document_title']} | {c['rule']} | page {c['page_start']} | score {c['score']:.3f}")
