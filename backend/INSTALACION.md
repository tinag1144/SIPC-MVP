# Guía de Instalación y Despliegue Local

Esta guía describe los pasos necesarios para levantar el entorno de desarrollo del backend de SIPC-Formosa.

## Requisitos Previos
- **Python**: Versión 3.10 o superior instalada.
- **PostgreSQL**: Base de datos activa corriendo localmente o mediante Docker.
- **Git**: Para el control de versiones.

---

## Paso 1: Clonar y configurar la carpeta de trabajo
Si aún no estás en la carpeta del backend, navega hacia ella:
```bash
cd backend
```

## Paso 2: Crear e instalar el entorno virtual de Python
Es recomendable aislar las dependencias del proyecto utilizando un entorno virtual.

### En Windows (PowerShell):
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### En Linux / macOS:
```bash
python3 -m venv venv
source venv/bin/activate
```

Una vez activado el entorno virtual, instala las dependencias:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Paso 3: Configurar las variables de entorno
Crea una copia del archivo `.env.example` y nómbrala `.env`:
```bash
cp .env.example .env
```
Edita `.env` para ajustar los valores de conexión de tu base de datos PostgreSQL local:
```env
DATABASE_URL=postgresql://<usuario>:<password>@localhost:5432/<nombre_bd>
```

---

## Paso 4: Levantar la Base de Datos y Aplicar Migraciones
Inicializa Alembic y aplica las migraciones base cuando estas estén definidas:
```bash
alembic upgrade head
```

---

## Paso 5: Ejecutar el Servidor de Desarrollo
Para arrancar el servidor FastAPI con recarga en caliente (hot reload):
```bash
uvicorn app.main:app --reload
```
El servidor estará accesible en: `http://127.0.0.1:8000`
Puedes acceder a la documentación interactiva en:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

---

## Paso 6: Correr las Pruebas Unitarias
Para verificar que el sistema funciona correctamente, ejecuta pytest parado en la carpeta `backend/`:
```bash
pytest
```
Esto correrá la suite de pruebas unitarias básicas verificando que el servidor levante de manera correcta.
