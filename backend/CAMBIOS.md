# Registro de Cambios (Changelog Técnico)

Bitácora incremental de cambios para el desarrollo del backend del sistema SIPC-Formosa.

---

## [2026-08-12] - Funcionalidad: Autenticación con JWT (Módulo 0)
- **Módulo**: 0 (Autenticación, Roles y Administración)
- **Implementaciones**:
  - Configuración e inicialización de la base de datos híbrida (soporte transparente para PostgreSQL y SQLite).
  - Implementación del modelo ORM `User` (`app/models/user.py`) con soporte nativo para claves primarias `UUID` e inyección de roles de usuario (`admin`, `supervisor`, `relevista`, `analista`) mediante enums no-nativos compatibles.
  - Creación de esquemas de Pydantic v2 (`app/schemas/user.py`, `app/schemas/token.py`) para validación y serialización de peticiones HTTP.
  - Implementación del hashing y verificación de contraseñas mediante la librería criptográfica nativa `bcrypt` (desacoplada de passlib para evitar obsolescencias).
  - Implementación de la generación y validación de tokens simétricos JWT (Access Token de 30 min y Refresh Token de 7 días).
  - Implementación de la dependencia reutilizable de FastAPI `get_current_user` en `app/routers/deps.py` que intercepta headers HTTP, valida firma/expiración y adjunta el perfil de usuario al contexto de peticiones protegidas.
  - Endpoints de API expuestos e integrados en `app/main.py` bajo el prefijo `/api/v1`:
    - `POST /api/v1/auth/login`: Autentica credenciales JSON (email y contraseña) y devuelve el par Access/Refresh Token.
    - `POST /api/v1/auth/refresh`: Renueva y rota el Access/Refresh Token a partir de un Refresh Token provisto.
    - `GET /api/v1/auth/me`: Retorna los datos del usuario actual (nombre, email, rol, estado activo) si se provee un Access Token válido en el encabezado.
  - Script independiente `app/seed.py` para inyectar al administrador por defecto.
  - Suite completa de 8 pruebas unitarias con `pytest` que simulan transacciones y bases de datos SQLite temporales en memoria usando `StaticPool`.
  - Configuración del archivo `docker-compose.yml` para levantar PostgreSQL y pgAdmin en un solo comando.

- **Archivos Creados/Modificados**:
  - [NEW] [docker-compose.yml](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/docker-compose.yml)
  - [NEW] [backend/.env](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/.env)
  - [NEW] [backend/app/core/config.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/app/core/config.py)
  - [NEW] [backend/app/core/database.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/app/core/database.py)
  - [NEW] [backend/app/core/security.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/app/core/security.py)
  - [NEW] [backend/app/models/user.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/app/models/user.py)
  - [NEW] [backend/app/schemas/user.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/app/schemas/user.py)
  - [NEW] [backend/app/schemas/token.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/app/schemas/token.py)
  - [NEW] [backend/app/routers/deps.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/app/routers/deps.py)
  - [NEW] [backend/app/routers/auth.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/app/routers/auth.py)
  - [NEW] [backend/app/seed.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/app/seed.py)
  - [NEW] [backend/tests/test_auth.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/tests/test_auth.py)
  - [MODIFY] [backend/app/main.py](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/app/main.py)
  - [MODIFY] [backend/requirements.txt](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/requirements.txt)
  - [MODIFY] [backend/README.md](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/README.md)
  - [MODIFY] [backend/INSTALACION.md](file:///c:/Users/IPF-2026/Documents/SIPCF-MVP/backend/INSTALACION.md)

- **Cómo probarlo**:
  1. Activar entorno virtual y levantar servidor: `uvicorn app.main:app --reload` (desde la carpeta `backend/`).
  2. Ejecutar pruebas unitarias automatizadas: `python -m pytest` para verificar el correcto funcionamiento.
  3. **Prueba Manual vía Swagger UI**:
     - Entrar a `http://localhost:8000/docs`.
     - Invocar `POST /api/v1/auth/login` con:
       ```json
       {
         "email": "admin@sipcformosa.gob.ar",
         "password": "adminpassword123"
       }
       ```
       Copiar la cadena `access_token` del JSON devuelto.
     - Presionar el botón superior derecho **Authorize** (candado) en Swagger UI, pegar el token copiado en el campo `Value` e iniciar sesión.
     - Invocar el endpoint `GET /api/v1/auth/me`. Retornará correctamente:
       ```json
       {
         "id": "<uuid-usuario>",
         "email": "admin@sipcformosa.gob.ar",
         "full_name": "Administrador SIPC-Formosa",
         "role": "admin",
         "is_active": true,
         "created_at": "...",
         "updated_at": "..."
       }
       ```
     - Invocar `POST /api/v1/auth/refresh` enviando el `refresh_token` obtenido en el login para verificar la rotación y emisión de nuevos tokens.
