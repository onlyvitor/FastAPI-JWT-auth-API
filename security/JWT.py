from models.models import User
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from fastapi.security import OAuth2PasswordBearer
import os

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

def create_token(user: User, duration_token= timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)) -> str:
    date_time_expiration= datetime.now(timezone.utc) + duration_token
    dic_info={"sub": user.id,"exp": date_time_expiration}
    encoded_jwt=jwt.encode(dic_info, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

