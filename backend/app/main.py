from fastapi import FastAPI
from app.core.config import settings
from app.routers import auth

app = FastAPI(
    title="SIPC-Formosa API",
    description="API Backend para el Sistema Integral de Gestión de Relevamiento y Procesamiento de Precios (Formosa)",
    version="0.1.0",
)

# Endpoint público para monitoreo de salud
@app.get("/health", tags=["Health Check"])
def health_check():
    return {"status": "ok"}

# Inclusión del router de autenticación bajo el prefijo global /api/v1
app.include_router(auth.router, prefix=settings.API_V1_STR)
