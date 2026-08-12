from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import (
    verify_password, 
    create_access_token, 
    create_refresh_token, 
    decode_token
)
from app.models.user import User
from app.schemas.user import UserResponse
from app.schemas.token import (
    LoginRequest, 
    TokenResponse, 
    TokenRefreshRequest, 
    TokenPayload
)
from app.routers.deps import get_current_user
from jose import JWTError

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post(
    "/login", 
    response_model=TokenResponse,
    summary="Iniciar Sesión (Login)",
    description="Autentica a un usuario mediante email y contraseña, retornando un Access Token (30 min) y un Refresh Token (7 días)."
)
def login(request_data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == request_data.email).first()
    
    if not user or not verify_password(request_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales de acceso incorrectas.",
        )
        
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="El usuario se encuentra inactivo.",
        )
        
    access_token = create_access_token(subject=user.id)
    refresh_token = create_refresh_token(subject=user.id)
    
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

@router.post(
    "/refresh", 
    response_model=TokenResponse,
    summary="Renovar Access Token",
    description="Genera un nuevo par de Access y Refresh tokens a partir de un Refresh Token válido y no expirado."
)
def refresh_token(request_data: TokenRefreshRequest, db: Session = Depends(get_db)):
    try:
        payload = decode_token(request_data.refresh_token)
        token_data = TokenPayload(**payload)
        
        if token_data.type != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Tipo de token inválido para renovación (se requiere Refresh Token).",
            )
            
        if token_data.sub is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="El token no contiene identificación de usuario.",
            )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token inválido o expirado.",
        )
        
    import uuid
    try:
        user_uuid = uuid.UUID(token_data.sub)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identificador de usuario inválido en el token.",
        )
        
    user = db.query(User).filter(User.id == user_uuid).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="El usuario asociado al token no existe.",
        )
        
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="El usuario asociado al token se encuentra inactivo.",
        )
        
    new_access_token = create_access_token(subject=user.id)
    new_refresh_token = create_refresh_token(subject=user.id)
    
    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer"
    }

@router.get(
    "/me", 
    response_model=UserResponse,
    summary="Obtener Perfil de Usuario Autenticado",
    description="Retorna la información del usuario correspondiente al token de acceso provisto."
)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user
