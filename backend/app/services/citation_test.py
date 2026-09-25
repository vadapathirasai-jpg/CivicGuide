"""
Quick citation test.
Run with: python -m backend.app.services.citation_test
"""
from backend.app.services.citation import generate_citations

MOCK_SOURCES = [
    {
        "chunk_id": "abc123",
        "doc_id": "TNCDBR_2019",
        "document_title": "Tamil Nadu Combined Development and Building Rules, 2019",
        "source_url": "https://www.tnurbantree.tn.gov.in/TNCDBR_2019.pdf",
        "rule": "Rule 9",
        "section": None,
        "form": None,
        "page_start": 32,
        "page_end": 32,
    },
    {
        "chunk_id": "def456",
        "doc_id": "TN_TCP_ACT_1971",
        "document_title": "Tamil Nadu Town and Country Planning Act, 1971",
        "source_url": None,
        "rule": None,
        "section": "Section 47",
        "form": None,
        "page_start": 15,
        "page_end": 16,
    },
    # Duplicate — should be deduplicated
    {
        "chunk_id": "abc123",
        "doc_id": "TNCDBR_2019",
        "document_title": "Tamil Nadu Combined Development and Building Rules, 2019",
        "source_url": "https://www.tnurbantree.tn.gov.in/TNCDBR_2019.pdf",
        "rule": "Rule 9",
        "section": None,
        "form": None,
        "page_start": 32,
        "page_end": 32,
    },
]

if __name__ == "__main__":
    citations = generate_citations(MOCK_SOURCES)
    print(f"Generated {len(citations)} citations (expected 2 after dedup):\n")
    for c in citations:
        print(f"  {c['label']}")
        print(f"    source_url={c['source_url']}")
        print()
