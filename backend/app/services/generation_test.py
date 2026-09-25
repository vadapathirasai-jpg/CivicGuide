"""
Quick end-to-end generation test (Gemini + retrieval + citations).
Run with: python -m backend.app.services.generation_test
"""
from backend.app.services.generation import answer_query

TEST_QUERY = "What documents are required for building approval?"

if __name__ == "__main__":
    print(f"Query: {TEST_QUERY}\n")
    result = answer_query(TEST_QUERY, top_k=5)
    print("=== ANSWER ===")
    print(result["answer"])
    print(f"\n=== CITATIONS ({len(result['citations'])}) ===")
    for c in result["citations"]:
        print(f"  {c['label']}")
    print(f"\nRetrieved: {result['retrieved_count']} chunks")
