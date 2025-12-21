from fastapi import APIRouter, Depends
from app.database import SessionLocal
from app.auth.service import create_user, verify_email

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
def register(email: str, password: str):
    return create_user(email, password)

@router.get("/verify-email")
def verify(token: str):
    return verify_email(token)
