# SIPC-Formosa Backend

Sistema Integral de Gestión de Relevamiento y Procesamiento de Precios para el cálculo del Índice de Precios al Consumidor (IPC) de la Dirección de Estadística, Censos y Documentación de la Provincia de Formosa.

## Objetivo del Proyecto
Proporcionar una API backend robusta, segura y escalable para dar soporte al sistema web de supervisión y procesamiento estadístico, así como a la aplicación móvil utilizada por los relevistas de campo.

## Stack Tecnológico
- **Lenguaje**: Python 3.10+
- **Framework Web**: FastAPI
- **ORM**: SQLAlchemy
- **Migraciones**: Alembic
- **Base de Datos**: PostgreSQL
- **Autenticación**: JWT (Access & Refresh tokens) con hashing de contraseñas mediante bcrypt
- **Pruebas**: pytest

## Arquitectura del Proyecto
El backend está organizado siguiendo una arquitectura desacoplada por capas:
- **`app/main.py`**: Punto de entrada de la aplicación, inicializa la app FastAPI y configura middlewares y routers globales.
- **`app/core/`**: Configuraciones generales del sistema (seguridad, variables de entorno, constantes).
- **`app/models/`**: Modelos relacionales ORM de SQLAlchemy.
- **`app/schemas/`**: Modelos de datos de Pydantic para validación de entrada/salida (DTOs).
- **`app/routers/`**: Controladores y endpoints de la API ordenados por módulos y versiones.
- **`app/services/`**: Capa de servicios y lógica de negocio aislada.
- **`alembic/`**: Scripts de migración de base de datos.
- **`tests/`**: Suite de pruebas unitarias y de integración.

## Estructura de Carpetas
```
backend/
├── alembic/                # Historial de migraciones
├── app/
│   ├── core/               # Settings y seguridad
│   ├── models/             # Entidades SQLAlchemy
│   ├── schemas/            # Esquemas Pydantic
│   ├── routers/            # Rutas de FastAPI
│   ├── services/           # Lógica de negocio
│   └── main.py             # Instancia FastAPI
├── tests/                  # Pruebas automatizadas (pytest)
├── .env.example            # Plantilla de variables de entorno
├── CAMBIOS.md              # Bitácora incremental de cambios
├── INSTALACION.md          # Guía paso a paso para desplegar
├── README.md               # Descripción general
└── requirements.txt        # Dependencias del proyecto
```

## Estado de Módulos Funcionales (Backend)
- **Módulo 0**: Autenticación, Roles y Administración ( transversal ) ── 🟡 *En desarrollo (Base y Autenticación JWT implementadas)*
- **Módulo 1**: Gestión de Canasta y Base de Datos Jerárquica ── 🔴 *Pendiente*
- **Módulo 2**: Logística y Asignación de Salidas a Campo ── 🔴 *Pendiente*
- **Módulo 3**: Relevamiento de Campo (App Offline) ── 🔴 *Pendiente*
- **Módulo 4**: Validación y Control de Calidad (Supervisión) ── 🔴 *Pendiente*
- **Módulo 5**: Motor de Procesamiento y Cálculo Estadístico ── 🔴 *Pendiente*
- **Módulo 6**: Análisis, Monitoreo y Auditoría (Dashboard) ── 🔴 *Pendiente*
- **Módulo 7**: Interoperabilidad y Exportación hacia el ecosistema INDEC ── 🔴 *Pendiente*
