import hashlib
from typing import List, Dict, Any


def _make_citation_id(doc_id: str, chunk_id: str) -> str:
    """Deterministic short citation key from doc+chunk."""
    raw = f"{doc_id}::{chunk_id}"
    return hashlib.md5(raw.encode()).hexdigest()[:8]


def _short_doc_label(document_title: str) -> str:
    """Shorten well-known document titles to a concise label."""
    title = document_title or ""
    if "TNCDBR" in title or "Combined Development" in title:
        return "TNCDBR 2019"
    if "Town and Country Planning" in title:
        return "TN TCP Act 1971"
    if "Urban Local Bodies Act" in title:
        return "TN ULB Act 1998"
    if "Urban Local Bodies Rules" in title:
        return "TN ULB Rules 2023"
    return title[:40] if title else "Official Document"


def _build_label(citation_id: str, source: Dict[str, Any]) -> str:
    """Build a human-readable citation label like [C1] TNCDBR 2019 — Rule 9 — p.32"""
    doc_label = _short_doc_label(source.get("document_title", ""))
    rule = source.get("rule") or source.get("section") or source.get("form") or ""
    page = source.get("page_start")

    parts = [doc_label]
    if rule:
        parts.append(rule)
    if page:
        parts.append(f"p.{page}")

    return " — ".join(parts)


def generate_citations(sources: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Build deduplicated, numbered citation objects from Qdrant source metadata.
    Each citation gets a sequential [C1], [C2], ... label.
    """
    seen: set = set()
    citations: List[Dict[str, Any]] = []
    counter = 1

    for source in sources:
        doc_id = source.get("doc_id") or source.get("document_title", "")
        chunk_id = source.get("chunk_id", "")
        dedup_key = f"{doc_id}::{chunk_id}"

        if dedup_key in seen:
            continue
        seen.add(dedup_key)

        citation_id = f"C{counter}"
        label = f"[{citation_id}] {_build_label(citation_id, source)}"
        counter += 1

        citation = {
            "citation_id": citation_id,
            "label": label,
            "document_title": source.get("document_title", ""),
            "source_url": source.get("source_url") or None,
            "page_start": source.get("page_start"),
            "page_end": source.get("page_end"),
            "rule": source.get("rule") or None,
            "section": source.get("section") or None,
            "form": source.get("form") or None,
            "chunk_id": chunk_id,
        }
        citations.append(citation)

    return citations
