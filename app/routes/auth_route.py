# backend/app/routes/auth_route.py
import os
from uuid import uuid4

from fastapi import APIRouter, Depends, Form, File, UploadFile
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/auth", tags=["auth"])  # ✅ 정답

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/signup", response_model=schemas.UserOut)
async def signup(
    email: str = Form(...),
    nickname: str = Form(...),
    password: str = Form(...),
    profile: UploadFile | None = File(None),
    db: Session = Depends(get_db),
):
    profile_filename = None
    if profile:
        ext = os.path.splitext(profile.filename)[1]
        file_name = f"profile_{uuid4().hex}{ext}"
        save_path = os.path.join(UPLOAD_DIR, file_name)
        with open(save_path, "wb") as f:
            f.write(await profile.read())
        profile_filename = file_name

    user = crud.create_user(db, email, nickname, password, profile_filename)
    return user


@router.post("/login", response_model=schemas.UserOut)
def login(data: schemas.UserLogin, db: Session = Depends(get_db)):
    user = crud.login_user(db, data.email, data.password)
    return user
