import os

from datetime import datetime, timedelta

import jwt

from passlib.context import CryptContext


SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "super_secret_key"
)

ALGORITHM = "HS256"

TOKEN_EXPIRE_HOURS = 48


pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(
    password: str,
    hashed_password: str
):
    return pwd_context.verify(
        password,
        hashed_password
    )


def create_token(
    user_id: int,
    role: str
):
    payload = {
        "user_id": user_id,
        "role": role,
        "exp": datetime.utcnow()
        + timedelta(hours=TOKEN_EXPIRE_HOURS)
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


def decode_token(token: str):
    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    return payload