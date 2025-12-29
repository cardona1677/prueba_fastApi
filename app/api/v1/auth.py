from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.token import LoginRequest, Token
from app.services.auth_service import AuthService
from app.api.deps import get_db

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=Token)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate user and return JWT token.
    
    - **email**: User email
    - **password**: User password
    
    Returns JWT access token valid for 30 minutes (configurable).
    """
    return AuthService.authenticate_user(db, login_data)