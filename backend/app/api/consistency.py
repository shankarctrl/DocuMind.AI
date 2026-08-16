from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
from app.api.documents import DOCUMENT_STORE
from app.core.sample_documents import get_sample_document
from app.services.consistency_engine import consistency_engine

router = APIRouter(prefix="/consistency", tags=["consistency"])

class ConsistencyRequest(BaseModel):
    doc_id: str

@router.post("/analyze")
def analyze_consistency(req: ConsistencyRequest):
    """Run internal calculation and intra-document consistency analysis."""
    doc = DOCUMENT_STORE.get(req.doc_id) or get_sample_document(req.doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    result = consistency_engine.analyze_document(doc)
    return result
