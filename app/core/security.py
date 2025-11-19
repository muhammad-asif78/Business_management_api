# app/core/security.py
import bcrypt
from datetime import datetime, timedelta
from jose import jwt, JWTError
from fastapi import HTTPException, status
from dotenv import load_dotenv
import os

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_SECONDS = int(os.getenv("ACCESS_TOKEN_EXPIRE_SECONDS", 86400))


# --- PASSWORD HASHING ---
def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt.
    Truncate to 72 bytes to avoid bcrypt limitation.
    """
    if not password:
        raise ValueError("Password cannot be empty")
    # Truncate password to 72 bytes (bcrypt's limit)
    # Encode to bytes and truncate
    password_bytes = password.encode("utf-8")[:72]
    # Generate salt and hash
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    # Return as string (bcrypt returns bytes)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against the hashed value.
    """
    if not plain_password or not hashed_password:
        return False
    # Truncate password to 72 bytes (bcrypt's limit)
    password_bytes = plain_password.encode("utf-8")[:72]
    # Convert hashed_password back to bytes if it's a string
    if isinstance(hashed_password, str):
        hashed_bytes = hashed_password.encode("utf-8")
    else:
        hashed_bytes = hashed_password
    # Verify password
    return bcrypt.checkpw(password_bytes, hashed_bytes)


# --- JWT TOKENS ---
def create_access_token(data: dict, expires_delta: int = ACCESS_TOKEN_EXPIRE_SECONDS) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(seconds=expires_delta)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )


def verify_token_role(token: str, allowed_roles: list) -> dict:
    payload = decode_access_token(token)
    role = payload.get("role")

    if role not in allowed_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to access this resource"
        )
    return payload
