from fastapi import APIRouter
from app.schemas.query import QueryRequest
from app.schemas.response import QueryResponse
from app.services.generation import answer_query

router = APIRouter()


@router.post("/query", response_model=QueryResponse, summary="Query the CivicGuide RAG pipeline")
async def query_civicguide(request: QueryRequest) -> QueryResponse:
    """
    Submit a natural-language civic question.
    Returns a grounded answer, retrieved sources, and citations.
    """
    result = answer_query(query=request.query, top_k=request.top_k)
    return QueryResponse(**result)
