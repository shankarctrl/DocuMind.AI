import uuid
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.config import settings
from app.core.sample_documents import list_sample_documents, get_sample_document
from app.services.document_parser import parser

router = APIRouter(prefix="/documents", tags=["documents"])

# In-memory document session cache
DOCUMENT_STORE = {}

@router.get("/samples")
def get_samples():
    """List available benchmark sample documents."""
    return list_sample_documents()

@router.get("/sample/{sample_id}")
def load_sample(sample_id: str):
    """Load a preconfigured sample document with full verification facts."""
    doc = get_sample_document(sample_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Sample document not found")
    DOCUMENT_STORE[doc["id"]] = doc
    return doc

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload custom PDF or text document and parse text, tables, and metadata."""
    filename = file.filename or "uploaded_document"
    ext = Path(filename).suffix.lower()

    if ext not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"Unsupported file type. Allowed: {settings.ALLOWED_EXTENSIONS}")

    content = await file.read()
    if len(content) > settings.MAX_FILE_SIZE_MB * 1024 * 1024:
        raise HTTPException(status_code=400, detail=f"File exceeds maximum allowed size ({settings.MAX_FILE_SIZE_MB}MB)")

    doc_id = f"doc-{uuid.uuid4().hex[:8]}"

    if ext == ".pdf":
        doc_data = parser.parse_pdf(content, filename)
    else:
        text_str = content.decode("utf-8", errors="ignore")
        doc_data = parser.parse_text(text_str, filename)

    doc_data["id"] = doc_id
    DOCUMENT_STORE[doc_id] = doc_data

    return doc_data

@router.get("/{doc_id}")
def get_document(doc_id: str):
    """Retrieve document by ID."""
    doc = DOCUMENT_STORE.get(doc_id) or get_sample_document(doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc
