from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from app.api.documents import DOCUMENT_STORE
from app.core.sample_documents import get_sample_document
from app.services.claim_extractor import claim_extractor
from app.services.verification_core import verification_core

router = APIRouter(prefix="/verification", tags=["verification"])

class VerifyClaimRequest(BaseModel):
    doc_id: str
    claim: Dict[str, Any]

class VerifyDocRequest(BaseModel):
    doc_id: str
    claims: Optional[List[Dict[str, Any]]] = None

@router.post("/verify-claim")
async def verify_single_claim(req: VerifyClaimRequest):
    """Verify a single claim against web evidence with reliability ranking."""
    doc = DOCUMENT_STORE.get(req.doc_id) or get_sample_document(req.doc_id)
    doc_date = doc.get("doc_date", "2026-08-16") if doc else "2026-08-16"

    verified = await verification_core.verify_claim(req.claim, doc_date)
    return verified

@router.post("/verify-all")
async def verify_all_claims(req: VerifyDocRequest):
    """Verify all extracted claims from a document, evaluate sources, and produce full report."""
    doc = DOCUMENT_STORE.get(req.doc_id) or get_sample_document(req.doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    claims = req.claims
    if not claims:
        claims = claim_extractor.extract_claims(doc)

    doc_date = doc.get("doc_date", "2026-08-16")
    verified_claims = await verification_core.verify_all_claims(claims, doc_date)
    report = verification_core.generate_verification_report(doc, verified_claims)

    return {
        "doc_id": req.doc_id,
        "verified_claims": verified_claims,
        "report": report
    }

@router.get("/report/{doc_id}")
async def get_verification_report(doc_id: str):
    """Retrieve full verification dossier report for document."""
    doc = DOCUMENT_STORE.get(doc_id) or get_sample_document(doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    claims = claim_extractor.extract_claims(doc)
    doc_date = doc.get("doc_date", "2026-08-16")
    verified_claims = await verification_core.verify_all_claims(claims, doc_date)
    report = verification_core.generate_verification_report(doc, verified_claims)

    return report
