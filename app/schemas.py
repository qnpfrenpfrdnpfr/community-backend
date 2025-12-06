from pydantic import BaseModel
from typing import Optional


# ---------- User ----------
class UserCreate(BaseModel):
    email: str
    nickname: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str


class UserUpdate(BaseModel):
    nickname: Optional[str] = None
    password: Optional[str] = None


class UserOut(BaseModel):
    id: int
    email: str
    nickname: str
    profile_image: str | None = None

    class Config:
        from_attributes = True


# ---------- Post ----------
class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    author: str
    image: Optional[str] = None

    class Config:
        orm_mode = True


# ---------- Comment ----------
class CommentCreate(BaseModel):
    content: str


class CommentResponse(BaseModel):
    id: int
    content: str
    author: str

    class Config:
        orm_mode = True
