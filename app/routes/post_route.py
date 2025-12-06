# backend/app/routes/post_route.py
from fastapi import APIRouter, Depends, Form, File, UploadFile
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import PostResponse
from .. import crud
from ..auth_utils import get_current_user

router = APIRouter(prefix="/posts", tags=["posts"])


@router.post("/", response_model=PostResponse)
async def create_post(
    title: str = Form(...),
    content: str = Form(...),
    image: UploadFile | None = File(None),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    p = crud.create_post(db, current_user.id, title, content, image)
    return p


@router.get("/", response_model=list[PostResponse])
def list_posts(db: Session = Depends(get_db)):
    return crud.get_posts(db)


@router.get("/{post_id}", response_model=PostResponse)
def read_post(post_id: int, db: Session = Depends(get_db)):
    return crud.get_post(db, post_id)


@router.put("/{post_id}", response_model=PostResponse)
async def edit_post(
    post_id: int,
    title: str | None = Form(None),
    content: str | None = Form(None),
    image: UploadFile | None = File(None),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    p = crud.update_post(
        db, post_id, current_user.id, title, content, image
    )
    return p


@router.delete("/{post_id}")
async def remove_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return crud.delete_post(db, post_id, current_user.id)
