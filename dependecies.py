from database import db
from sqlalchemy.orm import sessionmaker
from models.models import User
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from security.JWT import SECRET_KEY, ALGORITHM, oauth2_scheme
from jose import jwt, JWTError

def catch_session():
    Session = sessionmaker(bind=db)
    session = Session()
    try:
        yield session
    finally:
        session.close()

def verify_token(token: str=Depends(oauth2_scheme), session: Session = Depends(catch_session)):
    try:
        dic_info=jwt.decode(token, SECRET_KEY, ALGORITHM)
        user_id= dic_info.get("sub")
        user= session.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="Could not validate credentials, verify if is a valid token")
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")
        