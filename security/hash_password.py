from passlib.context import CryptContext
import hashlib

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Hash SHA256 first, then bcrypt to handle passwords > 72 bytes"""
    # SHA256 hash da senha (sempre 64 chars = 64 bytes)
    sha256_hash = hashlib.sha256(password.encode()).hexdigest()
    # Depois aplica bcrypt
    return pwd_context.hash(sha256_hash)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password using same SHA256 + bcrypt method"""
    sha256_hash = hashlib.sha256(plain_password.encode()).hexdigest()
    return pwd_context.verify(sha256_hash, hashed_password)
