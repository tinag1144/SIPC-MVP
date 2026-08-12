import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar el archivo .env desde la raíz del backend
env_path = Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

class Settings:
    PROJECT_NAME: str = os.getenv("PROJECT_NAME", "SIPC-Formosa Backend")
    API_V1_STR: str = os.getenv("API_V1_STR", "/api/v1")
    
    # JWT Configuration
    SECRET_KEY: str = os.getenv("SECRET_KEY", "super-secret-key-for-development-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    REFRESH_TOKEN_EXPIRE_DAYS: int = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7"))
    
    # Database Configuration
    # Híbrido: Si no se provee DATABASE_URL, hace fallback a un archivo SQLite local
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", 
        "sqlite:///./sipc_formosa.db"
    )

settings = Settings()
