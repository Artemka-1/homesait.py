from fastapi import APIRouter, Depends
from app.database import SessionLocal
from app.auth.service import create_user, verify_email
from slowapi import Limiter
from slowapi.util import get_remote_address


@router.post("/register")
def register(email: str, password: str):
    return create_user(email, password)

@router.get("/verify-email")
def verify(token: str):
    return verify_email(token)
 

from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
router = APIRouter(prefix="/contacts")

@router.post("/")
@limiter.limit("5/minute")
def create_contact(name: str):
    return {"name": name}
