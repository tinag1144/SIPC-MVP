# Guía de Instalación y Despliegue Local - Backend SIPC-Formosa

Esta guía describe los pasos necesarios para levantar el entorno de desarrollo y pruebas del backend de SIPC-Formosa.

## Requisitos Previos
- **Python**: Versión 3.10 o superior instalada.
- **Git**: Para control de versiones.

---

## Opciones de Base de Datos
El backend ofrece soporte híbrido para almacenar datos en dos entornos de base de datos según tu preferencia:

### Opción A: Base de Datos pgAdmin o Local (PostgreSQL)
1. **Docker (Recomendado)**: Si tienes Docker instalado en tu máquina, puedes levantar un contenedor PostgreSQL y un servidor pgAdmin web con un solo comando ejecutado desde la raíz del workspace completo (donde está el archivo `docker-compose.yml`):
   ```bash
   docker compose up -d
   ```
   * Esto levantará:
     - PostgreSQL en `localhost:5432` con usuario `postgres` y contraseña `postgres`.
     - pgAdmin 4 en `http://localhost:5050` (Credenciales: `admin@sipcformosa.gob.ar` / `adminpassword123`).
2. **Nativo**: Si prefieres utilizar tu pgAdmin instalado localmente, crea una base de datos vacía llamada `sipc_formosa` en tu servidor PostgreSQL local de pgAdmin.
3. Configura el archivo `.env` del backend para apuntar a PostgreSQL (ver Paso 3).

### Opción B: SQLite local (Sin dependencias externas)
1. Si no tienes PostgreSQL ni Docker, no necesitas instalar nada. 
2. Configura el archivo `.env` del backend para apuntar al archivo SQLite local (ver Paso 3). SQLAlchemy creará automáticamente el archivo de base de datos en la raíz del backend al aplicar migraciones.

---

## Paso a Paso de Instalación

### Paso 1: Configurar el Entorno Virtual de Python
Abre una terminal (ej: PowerShell en Windows) en la carpeta del backend (`c:\Users\IPF-2026\Documents\SIPCF-MVP\backend`):
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Paso 2: Instalar Dependencias
Con el entorno virtual activado, actualiza pip e instala los requerimientos:
```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

### Paso 3: Configurar Variables de Entorno (`.env`)
Crea una copia de `.env.example` y llámala `.env` en la raíz del directorio `backend/`:
```powershell
cp .env.example .env
```
Edita `.env` para activar la base de datos de tu elección:

* **Para usar SQLite (Predeterminada por facilidad)**:
  ```env
  DATABASE_URL=sqlite:///./sipc_formosa.db
  ```
* **Para usar PostgreSQL (pgAdmin / Docker)**:
  ```env
  DATABASE_URL=postgresql://postgres:postgres@localhost:5432/sipc_formosa
  ```

Asegúrate de configurar valores de prueba para JWT (puedes dejarlos por defecto para desarrollo local):
- `SECRET_KEY`: Llave de firma simétrica.
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Expiración de Access Token (Default: 30 minutos).
- `REFRESH_TOKEN_EXPIRE_DAYS`: Expiración de Refresh Token (Default: 7 días).

### Paso 4: Correr las Migraciones de Base de Datos
Aplica el esquema de tablas en la base de datos vacía ejecutando:
```powershell
python -m alembic upgrade head
```

### Paso 5: Cargar Datos de Semilla (Seeding)
Pobla la base de datos con el usuario administrador por defecto (`admin@sipcformosa.gob.ar` / `adminpassword123`) corriendo:
```powershell
python app/seed.py
```

### Paso 6: Levantar el Servidor de Desarrollo
Corre el servidor web con recarga en caliente:
```powershell
uvicorn app.main:app --reload
```
La aplicación estará disponible en `http://127.0.0.1:8000`.

* **Documentación Interactiva (Swagger UI)**: `http://127.0.0.1:8000/docs`
* **Documentación Alternativa (ReDoc)**: `http://127.0.0.1:8000/redoc`

---

## Ejecución de Pruebas Unitarias
Para correr la suite de pruebas unitarias automatizadas (`pytest`) sobre una base de datos aislada en memoria:
```powershell
python -m pytest
```
