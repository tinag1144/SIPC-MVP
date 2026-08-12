# Registro de Cambios (Changelog Técnico)

Bitácora incremental de cambios para el desarrollo del backend del sistema SIPC-Formosa.

---

## [2026-08-12] - Estructura Inicial del Proyecto
- **Módulo**: General (Estructura Inicial)
- **Cambios**:
  - Inicialización del repositorio Git local y configuración de `.gitignore` para Python.
  - Creación de la estructura de carpetas por capas (`app/core`, `app/models`, `app/schemas`, `app/routers`, `app/services`).
  - Creación de instancia inicial de FastAPI en `app/main.py` con endpoint `/health`.
  - Configuración inicial de dependencias en `requirements.txt`.
  - Configuración inicial de variables de entorno en `.env.example`.
  - Creación de test dummy en `tests/test_main.py` para validar el endpoint `/health`.
  - Creación de archivos de documentación base (`README.md`, `INSTALACION.md` y `CAMBIOS.md`).
- **Cómo probarlo**:
  1. Instalar dependencias: `pip install -r backend/requirements.txt`
  2. Ejecutar la app localmente desde la carpeta `backend/`: `uvicorn app.main:app --reload`
  3. Probar el endpoint `GET http://127.0.0.1:8000/health`. Respuesta esperada: `{"status": "ok"}`.
  4. Correr las pruebas unitarias: `pytest` desde la carpeta `backend/`.
