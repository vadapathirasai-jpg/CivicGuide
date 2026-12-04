import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Kovai CivicGuide API"
    assert data["version"] == "1.0.0"
    assert data["docs"] == "/docs"

def test_health():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "Kovai CivicGuide API"

def test_query_valid():
    payload = {
        "query": "What documents are required for building approval?",
        "top_k": 5
    }
    response = client.post("/api/v1/query", json=payload)
    assert response.status_code == 200
    data = response.json()
    
    assert "query" in data
    assert data["query"] == payload["query"]
    assert "answer" in data
    assert "sources" in data
    assert "citations" in data
    assert "retrieved_count" in data
    assert type(data["sources"]) == list
    assert type(data["citations"]) == list

def test_query_empty():
    payload = {
        "query": "   ",
        "top_k": 5
    }
    response = client.post("/api/v1/query", json=payload)
    # Pydantic validation should catch this
    assert response.status_code == 422

def test_query_invalid_top_k_low():
    payload = {
        "query": "test",
        "top_k": 0
    }
    response = client.post("/api/v1/query", json=payload)
    assert response.status_code == 422

def test_query_invalid_top_k_high():
    payload = {
        "query": "test",
        "top_k": 15
    }
    response = client.post("/api/v1/query", json=payload)
    assert response.status_code == 422
