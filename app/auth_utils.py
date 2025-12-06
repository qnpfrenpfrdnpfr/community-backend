# backend/app/auth_utils.py
from fastapi import Depends, Header, HTTPException
from sqlalchemy.orm import Session

from .database import get_db
from . import crud, models


def get_current_user(
    x_user_id: int = Header(..., alias="X-User-Id"),
    db: Session = Depends(get_db),
) -> models.User:
    user = crud.get_user(db, x_user_id)
    if not user:
        raise HTTPException(status_code=401, detail="인증 정보가 올바르지 않습니다.")
    return user
