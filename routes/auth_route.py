from fastapi import APIRouter, HTTPException, Depends, status
from models.models import User
from sqlalchemy.orm import Session
from schema.schema_user import UserCreate
from schema.login_schema import LoginCreate
from dependecies import catch_session, verify_token
from security.hash_password import hash_password, verify_password
from security.JWT import create_token
from datetime import timedelta

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.post("/create_account", status_code=201)
def create_account(user: UserCreate, session: Session = Depends(catch_session)):
    # check if user exists
    db_user = session.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User already exists")

    # hash the incoming password and create the user
    hashed_password = hash_password(user.password)
    new_user = User(
        username=user.username,
        email=user.email,
        password_hash=hashed_password
    )

    try:
        session.add(new_user)
        session.commit()
        session.refresh(new_user)
    except Exception:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Error creating user")

    return {"message": "User created successfully", "user_id": str(new_user.id)}

@auth_router.post("/login")
def login_for_access_token(user: LoginCreate, session: Session = Depends(catch_session)):
    # check if user exists
    db_user = session.query(User).filter(User.email == user.email).first()
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    # verify password
    if not verify_password(user.password, db_user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect password")
    # create JWT token
    user_id = User(id=db_user.id)
    access_token = create_token(user_id)
    refresh_token = create_token(user_id, duration_token=timedelta(days=7))
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
         "token_type": "bearer"
           }

@auth_router.get("/refresh_token")

async def use_refresh_token(user: User = Depends(verify_token)):
    access_token = create_token(user.id)
    return {
        "access_token": access_token,
         "token_type": "bearer"
           }