from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from app.api.documents import DOCUMENT_STORE
from app.core.sample_documents import get_sample_document
from app.services.claim_extractor import claim_extractor
from app.services.consistency_engine import consistency_engine
from app.services.rag_engine import rag_engine

router = APIRouter(prefix="/rag", tags=["rag"])

class RAGQueryRequest(BaseModel):
    doc_id: str
    query: str
    verified_claims: Optional[List[Dict[str, Any]]] = None

@router.post("/query")
def query_document(req: RAGQueryRequest):
    """Answer user questions with grounded citations and verification context."""
    doc = DOCUMENT_STORE.get(req.doc_id) or get_sample_document(req.doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    claims = req.verified_claims or claim_extractor.extract_claims(doc)
    consistency_data = consistency_engine.analyze_document(doc)

    response = rag_engine.answer_query(req.query, doc, claims, consistency_data)
    return response
