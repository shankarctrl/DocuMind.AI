from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.documents import router as documents_router
from app.api.consistency import router as consistency_router
from app.api.claims import router as claims_router
from app.api.verification import router as verification_router
from app.api.rag import router as rag_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Multimodal Document Intelligence, Arithmetic Consistency Checking & Evidence-Based Web Verification Platform"
)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount API routes
app.include_router(documents_router, prefix=settings.API_PREFIX)
app.include_router(consistency_router, prefix=settings.API_PREFIX)
app.include_router(claims_router, prefix=settings.API_PREFIX)
app.include_router(verification_router, prefix=settings.API_PREFIX)
app.include_router(rag_router, prefix=settings.API_PREFIX)

@app.get("/")
def root():
    return {
        "status": "online",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "endpoints": {
            "documents": f"{settings.API_PREFIX}/documents",
            "consistency": f"{settings.API_PREFIX}/consistency",
            "claims": f"{settings.API_PREFIX}/claims",
            "verification": f"{settings.API_PREFIX}/verification",
            "rag": f"{settings.API_PREFIX}/rag"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": settings.APP_NAME}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
