# backend/app/routes/user_route.py
from fastapi import APIRouter, Depends, Form, File, UploadFile
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import UserOut
from .. import crud
from ..auth_utils import get_current_user

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserOut)
def read_me(current_user=Depends(get_current_user)):
    return current_user


@router.put("/me", response_model=UserOut)
async def update_me(
    username: str = Form(...),
    profile_image: UploadFile | None = File(None),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    user = crud.update_user(db, current_user.id, username, profile_image)
    return user


@router.delete("/me")
async def delete_me(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return crud.delete_user(db, current_user.id)
