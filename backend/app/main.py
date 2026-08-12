from fastapi import FastAPI

app = FastAPI(
    title="SIPC-Formosa API",
    description="API Backend para el Sistema Integral de Gestión de Relevamiento y Procesamiento de Precios (Formosa)",
    version="0.1.0",
)

@app.get("/health", tags=["Health Check"])
def health_check():
    return {"status": "ok"}
