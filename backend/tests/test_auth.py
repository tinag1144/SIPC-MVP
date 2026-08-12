import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.core.database import Base, get_db
from app.core.security import get_password_hash
from app.models.user import User, UserRole

# Base de datos aislada en memoria para pruebas
from sqlalchemy.pool import StaticPool

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(name="db_session")
def fixture_db_session():
    """Fixture que crea las tablas y usuarios de prueba al inicio y las destruye al finalizar."""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    
    # Crear un usuario administrador para pruebas
    hashed_pwd = get_password_hash("testpassword123")
    user = User(
        email="test_admin@sipcformosa.gob.ar",
        hashed_password=hashed_pwd,
        full_name="Admin de Pruebas",
        role=UserRole.ADMIN,
        is_active=True
    )
    db.add(user)
    
    # Crear un usuario inactivo para pruebas
    inactive_user = User(
        email="test_inactive@sipcformosa.gob.ar",
        hashed_password=hashed_pwd,
        full_name="Usuario Inactivo Test",
        role=UserRole.RELEVISTA,
        is_active=False
    )
    db.add(inactive_user)
    
    db.commit()
    yield db
    db.close()
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(name="client")
def fixture_client(db_session):
    """Fixture que sobreescribe la dependencia get_db de FastAPI."""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
            
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_login_success(client):
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "test_admin@sipcformosa.gob.ar", "password": "testpassword123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"


def test_login_incorrect_credentials(client):
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "test_admin@sipcformosa.gob.ar", "password": "wrongpassword"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Credenciales de acceso incorrectas."


def test_login_inactive_user(client):
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "test_inactive@sipcformosa.gob.ar", "password": "testpassword123"}
    )
    assert response.status_code == 403
    assert response.json()["detail"] == "El usuario se encuentra inactivo."


def test_get_me_success(client):
    # 1. Login para conseguir token de acceso
    login_resp = client.post(
        "/api/v1/auth/login",
        json={"email": "test_admin@sipcformosa.gob.ar", "password": "testpassword123"}
    )
    token = login_resp.json()["access_token"]
    
    # 2. Petición protegida /me con Bearer token
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/api/v1/auth/me", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "test_admin@sipcformosa.gob.ar"
    assert data["role"] == "admin"
    assert data["is_active"] is True
    assert "id" in data


def test_get_me_unauthorized(client):
    # Caso A: Sin encabezado de autorización
    response = client.get("/api/v1/auth/me")
    assert response.status_code == 401

    # Caso B: Con token corrupto/inválido
    headers = {"Authorization": "Bearer token_invalido_de_prueba"}
    response = client.get("/api/v1/auth/me", headers=headers)
    assert response.status_code == 401
    assert response.json()["detail"] == "Token inválido o expirado."


def test_refresh_token_success(client):
    # 1. Login para conseguir Refresh Token
    login_resp = client.post(
        "/api/v1/auth/login",
        json={"email": "test_admin@sipcformosa.gob.ar", "password": "testpassword123"}
    )
    refresh_token = login_resp.json()["refresh_token"]
    
    # 2. Renovación enviando refresh token en cuerpo JSON
    response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": refresh_token}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"


def test_refresh_token_invalid(client):
    response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": "token_refresh_invalido_de_prueba"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Refresh token inválido o expirado."
