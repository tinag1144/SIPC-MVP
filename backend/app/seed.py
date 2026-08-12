import sys
from pathlib import Path

# Agregar el directorio backend al path para resolver las importaciones de la app
sys.path.append(str(Path(__file__).resolve().parent.parent))

from app.core.database import SessionLocal
from app.core.security import get_password_hash
from app.models.user import User, UserRole

def seed_db():
    db = SessionLocal()
    try:
        # Buscar si ya existe el usuario administrador
        admin = db.query(User).filter(User.email == "admin@sipcformosa.gob.ar").first()
        if not admin:
            admin_user = User(
                email="admin@sipcformosa.gob.ar",
                hashed_password=get_password_hash("adminpassword123"),
                full_name="Administrador SIPC-Formosa",
                role=UserRole.ADMIN,
                is_active=True
            )
            db.add(admin_user)
            db.commit()
            print("Base de datos poblada exitosamente con el usuario administrador.")
            print("Email: admin@sipcformosa.gob.ar")
            print("Password: adminpassword123")
        else:
            print("El usuario administrador ya existe en la base de datos. Omitiendo seed.")
    except Exception as e:
        print(f"Error durante el seeding de base de datos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_db()
