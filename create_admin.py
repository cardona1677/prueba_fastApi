from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

db = SessionLocal()

email = "admin@example.com"
password = "admin123"

user = db.query(User).filter(User.email == email).first()

if not user:
    user = User(
        email=email,
        hashed_password=get_password_hash(password)
    )
    db.add(user)
    db.commit()
    print("✅ Usuario admin creado")
else:
    print("ℹ️ Usuario admin ya existe")

db.close()
