from pydantic import BaseModel, field_validator


class QueryRequest(BaseModel):
    query: str
    top_k: int = 5

    @field_validator("query")
    @classmethod
    def query_must_not_be_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("query must not be empty")
        return v

    @field_validator("top_k")
    @classmethod
    def top_k_must_be_in_range(cls, v: int) -> int:
        if v < 1 or v > 10:
            raise ValueError("top_k must be between 1 and 10")
        return v
