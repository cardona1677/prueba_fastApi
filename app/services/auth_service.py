from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.token import LoginRequest, Token
from app.core.security import verify_password, create_access_token
from app.core.exceptions import UnauthorizedException


class AuthService:
    @staticmethod
    def authenticate_user(db: Session, login_data: LoginRequest) -> Token:
        """Authenticate user and return JWT token."""
        user = db.query(User).filter(User.email == login_data.email).first()
        
        if not user:
            raise UnauthorizedException(detail="Incorrect email or password")
        
        if not verify_password(login_data.password, user.hashed_password):
            raise UnauthorizedException(detail="Incorrect email or password")
        
        access_token = create_access_token(data={"sub": user.email})
        
        return Token(access_token=access_token, token_type="bearer")