import os
import google.generativeai as genai
from typing import Dict, Any, List
from backend.app.services.retrieval import retrieve_chunks

def get_gemini_model():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set")
    genai.configure(api_key=api_key)
    # Use GEMINI_MODEL from env, defaulting to gemini-2.5-flash
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    return genai.GenerativeModel(model_name)

SYSTEM_PROMPT = """You are the official-source-grounded assistant for Kovai CivicGuide.

Your task is to explain municipal rules and procedures using ONLY the official source excerpts supplied below.

The supplied source excerpts are the only authoritative context available for this response.

Never use outside knowledge.
Never invent missing information.
Never fabricate legal requirements.
Never fabricate citations.

If the supplied sources do not contain enough information, clearly state that the available official sources do not provide enough information.

When explaining a requirement, preserve the meaning of the original regulation.

Distinguish clearly between what the source explicitly states and what cannot be determined from the supplied sources.
"""

def build_context(chunks: List[Dict[str, Any]]) -> str:
    context_parts = []
    for idx, chunk in enumerate(chunks, 1):
        # Extract basic info
        doc_title = chunk.get("document_title", "Unknown Document")
        c_type = chunk.get("content_type", "N/A")
        rule = chunk.get("rule") or chunk.get("section") or chunk.get("form") or chunk.get("part") or "N/A"
        page = chunk.get("page_start", "N/A")
        url = chunk.get("source_url", "N/A")
        ctx = chunk.get("context", "N/A")
        text = chunk.get("text", "")
        
        part = f"SOURCE {idx}\n"
        part += f"Document: {doc_title}\n"
        part += f"Content Type: {c_type}\n"
        part += f"Rule/Section/Form: {rule}\n"
        part += f"Page: {page}\n"
        part += f"Source URL: {url}\n"
        part += f"Context: {ctx}\n"
        part += f"Text:\n{text}\n"
        context_parts.append(part)
        
    return "\n".join(context_parts)

def answer_query(query: str, top_k: int = 5) -> Dict[str, Any]:
    if not query or not query.strip():
        return {
            "query": query,
            "answer": "The user query is empty.",
            "sources": [],
            "citations": [],
            "retrieved_count": 0
        }
        
    # 1 & 2 & 3. Retrieve top-k chunks
    try:
        retrieved_chunks = retrieve_chunks(query, top_k=top_k)
    except Exception as e:
        return {
            "query": query,
            "answer": f"Retrieval failed: {str(e)}",
            "sources": [],
            "citations": [],
            "retrieved_count": 0
        }
        
    if not retrieved_chunks:
        return {
            "query": query,
            "answer": "The available official CivicGuide sources do not contain enough information to answer this question.",
            "sources": [],
            "citations": [],
            "retrieved_count": 0
        }
        
    # 4. Build context
    context_str = build_context(retrieved_chunks)
    
    # 5. Build prompt
    prompt = f"{SYSTEM_PROMPT}\n\nUSER QUESTION:\n{query}\n\nOFFICIAL SOURCE CONTEXT:\n{context_str}"
    
    # 6. Call Gemini
    sources_info = []
    for chunk in retrieved_chunks:
        sources_info.append({
            "chunk_id": chunk.get("chunk_id"),
            "document_title": chunk.get("document_title"),
            "source_url": chunk.get("source_url"),
            "page_start": chunk.get("page_start"),
            "page_end": chunk.get("page_end"),
            "content_type": chunk.get("content_type"),
            "rule": chunk.get("rule"),
            "section": chunk.get("section"),
            "form": chunk.get("form"),
            "score": chunk.get("score")
        })

    try:
        model = get_gemini_model()
        response = model.generate_content(prompt)
        answer = response.text
    except Exception as e:
        answer = f"Gemini API generation failed: {str(e)}"
        
    from backend.app.services.citation import generate_citations
    citations = generate_citations(sources_info)
        
    return {
        "query": query,
        "answer": answer.strip(),
        "sources": sources_info,
        "citations": citations,
        "retrieved_count": len(sources_info)
    }
