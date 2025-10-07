from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from src.lending_system.schemas.user import UserRegister, Role, RegisteredUser
from src.lending_system.repository.auth import AuthRepo
from src.lending_system.services.authentication import Authentication as auth
from src.lending_system.db.session import get_db
from typing import Annotated

router = APIRouter(tags=["authentication"])

@router.post('/register')
async def registeration(credentials: UserRegister, role : Role, db = Depends(get_db)):
    message = AuthRepo.register(credentials, role, db)
    return message

@router.post('/login')
async def login(creds: Annotated[OAuth2PasswordRequestForm, Depends()], db = Depends(get_db)):
    user = AuthRepo.validate_user(creds.username, creds.password, db)
    access_token = auth.generate_token(user.id, user.role)
    return access_token

@router.get('/user', response_model=list[RegisteredUser])
async def all_users(db = Depends(get_db)):
    users = AuthRepo.authenticated_users(db)
    return users