from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# =========================
# USERS
# =========================

class UserCreate(BaseModel):
    username: str
    password: str


class UserUpdate(BaseModel):
    username: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None


class UserOut(BaseModel):
    id: int
    username: str
    role: str

    class Config:
        from_attributes = True


# =========================
# AUTH
# =========================

class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    token: str


# =========================
# ADVERTISEMENTS
# =========================

class AdvertisementCreate(BaseModel):
    title: str
    description: Optional[str] = None

    price: float = Field(
        ...,
        gt=0
    )


class AdvertisementUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None

    price: Optional[float] = Field(
        None,
        gt=0
    )


class AdvertisementOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    price: float
    created_at: datetime
    owner_id: int

    class Config:
        from_attributes = True