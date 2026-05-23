from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from ..database.connections import SessionLocal
from ..models.models import User, BlacklistedToken
from ..schemas.schemas import (
    UserRegister,
    UserLogin, ForgotPassword, ResetPassword
)
from ..utils.hashing import (
    hash_password,
    verify_password
)
from ..utils.token import create_access_token, create_refresh_token ,get_current_user, oauth2_scheme
from ..utils.email import send_reset_email

import secrets

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

@router.post("/register")
def register(
    request: UserRegister,
    db: Session = Depends(get_db)
):

    hashed_password = hash_password(request.password)

    new_user = User(
        username=request.username,
        email=request.email,
        password=hashed_password
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message": "User Registered Successfully",
        "token_type": "bearer",
        "status": "Registration Successful",
        "user": {
            "id": new_user.id,
            "username": new_user.username,
            "email": new_user.email
        }
    }

@router.post("/login")
def login(
    request: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.username == request.username
    ).first()

    if not user:

        return {
            "message": "Invalid Username"
        }

    if not verify_password(
        request.password,
        user.password
    ):

        return {
            "message": "Invalid Password"
        }

    access_token = create_access_token(
        data={
            "sub": user.username
        }
    )

    refresh_token = create_refresh_token({
        "sub": user.username,
        "token": access_token,
    })

    return {

        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "status": "Login Successful"
    }
    


@router.post("/forgot-password")
async def forgot_password(
    request: ForgotPassword,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == request.email
    ).first()

    if not user:

        return {
            "message": "Email not found"
        }

    reset_token = secrets.token_hex(32)

    user.reset_token = reset_token

    db.commit()

    background_tasks.add_task(
        send_reset_email,
        user.email,
        reset_token
    )

    return {
        "reset_token": reset_token
    }

@router.post("/reset-password")
def reset_password(
    request: ResetPassword,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.reset_token == request.reset_token
    ).first()

    if not user:
        return {
            "message": "Invalid token"
        }

    user.password = hash_password(
        request.password
    )

    user.reset_token = None

    db.commit()

    return {
        "message": "Password reset successful"
    }

@router.post("/logout")
def logout(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    blacklisted_token = BlacklistedToken(
        token=token
    )

    db.add(blacklisted_token)

    db.commit()

    return {
        "message": "Logged out successfully"
    }

@router.get("/me")
def current_user(
    current_user: str = Depends(get_current_user)
):

    return {
        "message": f"Hello, {current_user}!",
        "token_type": "bearer",
        "status": "User Info Retrieved Successfully"
    }

@router.get("/dashboard")
def dashboard(
    current_user: str = Depends(get_current_user)
):

    return {
        "message": f"Welcome {current_user}",
        "token_type": "bearer",
        "status": "Dashboard Accessed Successfully"
    }