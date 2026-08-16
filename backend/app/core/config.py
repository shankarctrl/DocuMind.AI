import os
from pathlib import Path
from pydantic import BaseModel

class Settings(BaseModel):
    APP_NAME: str = "DocuMind AI"
    APP_VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    UPLOAD_DIR: Path = Path(__file__).resolve().parent.parent.parent / "uploads"
    MAX_FILE_SIZE_MB: int = 25
    ALLOWED_EXTENSIONS: list[str] = [".pdf", ".png", ".jpg", ".jpeg", ".txt", ".json"]
    DEFAULT_CONFIDENCE_THRESHOLD: float = 0.70
    SIMULATED_SEARCH_ENABLED: bool = True
    LIVE_WEB_SEARCH_ENABLED: bool = True

settings = Settings()
settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
