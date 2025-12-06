# backend/app/routes/comment_route.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import CommentCreate, CommentResponse
from .. import crud
from ..auth_utils import get_current_user

router = APIRouter(prefix="/posts/{post_id}/comments", tags=["comments"])


@router.get("/", response_model=list[CommentResponse])
def list_comments(post_id: int, db: Session = Depends(get_db)):
    return crud.get_comments(db, post_id)


@router.post("/", response_model=CommentResponse)
def create_comment(
    post_id: int,
    data: CommentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    c = crud.create_comment(db, post_id, current_user.id, data.content)
    return c


@router.delete("/{comment_id}")
def delete_comment(
    post_id: int,
    comment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return crud.delete_comment(db, post_id, comment_id, current_user.id)
