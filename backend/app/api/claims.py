from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, List
from app.api.documents import DOCUMENT_STORE
from app.core.sample_documents import get_sample_document
from app.services.claim_extractor import claim_extractor

router = APIRouter(prefix="/claims", tags=["claims"])

class ExtractClaimsRequest(BaseModel):
    doc_id: str

@router.post("/extract")
def extract_claims(req: ExtractClaimsRequest):
    """Extract atomic factual claims from document."""
    doc = DOCUMENT_STORE.get(req.doc_id) or get_sample_document(req.doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    claims = claim_extractor.extract_claims(doc)
    return {"doc_id": req.doc_id, "claims_count": len(claims), "claims": claims}
