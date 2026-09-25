from typing import Any, Dict, List, Optional
from pydantic import BaseModel


class CitationSchema(BaseModel):
    citation_id: str
    label: str
    document_title: Optional[str] = None
    source_url: Optional[str] = None
    page_start: Optional[int] = None
    page_end: Optional[int] = None
    rule: Optional[str] = None
    section: Optional[str] = None
    form: Optional[str] = None
    chunk_id: Optional[str] = None


class SourceSchema(BaseModel):
    chunk_id: Optional[str] = None
    document_title: Optional[str] = None
    source_url: Optional[str] = None
    page_start: Optional[int] = None
    page_end: Optional[int] = None
    content_type: Optional[str] = None
    rule: Optional[str] = None
    section: Optional[str] = None
    form: Optional[str] = None
    score: Optional[float] = None


class QueryResponse(BaseModel):
    query: str
    answer: str
    sources: List[SourceSchema] = []
    citations: List[CitationSchema] = []
    retrieved_count: int = 0
