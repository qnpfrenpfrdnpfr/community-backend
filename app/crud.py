# backend/app/crud.py
from fastapi import HTTPException
from sqlalchemy.orm import Session

from . import models, schemas


# ---------- User ----------
def get_user(db: Session, user_id: int) -> models.User | None:
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> models.User | None:
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(
    db: Session,
    email: str,
    nickname: str,
    password: str,
    profile_image: str | None,
) -> models.User:
    if get_user_by_email(db, email):
        raise HTTPException(status_code=400, detail="이미 가입된 이메일입니다.")

    user = models.User(
        email=email,
        nickname=nickname,
        password=password,
        profile_image=profile_image,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def login_user(db: Session, email: str, password: str) -> models.User:
    user = get_user_by_email(db, email)
    if not user or user.password != password:
        raise HTTPException(status_code=400, detail="이메일 또는 비밀번호가 올바르지 않습니다.")
    return user


def update_user(
    db: Session, user_id: int, data: schemas.UserUpdate
) -> models.User:
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="사용자를 찾을 수 없습니다.")

    if data.nickname is not None:
        user.nickname = data.nickname
    if data.password is not None:
        user.password = data.password

    db.commit()
    db.refresh(user)
    return user


# ---------- Post ----------
def create_post(
    db: Session,
    user_id: int,
    title: str,
    content: str,
    image_filename: str | None,
) -> models.Post:
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="작성자를 찾을 수 없습니다.")

    post = models.Post(
        title=title,
        content=content,
        image=image_filename,
        author_id=user_id,
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


def get_posts(db: Session) -> list[schemas.PostResponse]:
    posts = db.query(models.Post).order_by(models.Post.id.desc()).all()
    result: list[schemas.PostResponse] = []
    for p in posts:
        result.append(
            schemas.PostResponse(
                id=p.id,
                title=p.title,
                content=p.content,
                author=p.author.nickname,
                image=p.image,
            )
        )
    return result


def get_post(db: Session, post_id: int) -> schemas.PostResponse:
    p = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="게시글을 찾을 수 없습니다.")
    return schemas.PostResponse(
        id=p.id,
        title=p.title,
        content=p.content,
        author=p.author.nickname,
        image=p.image,
    )


def update_post(
    db: Session,
    post_id: int,
    user_id: int,
    title: str | None,
    content: str | None,
    image_filename: str | None,
) -> schemas.PostResponse:
    p = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="게시글을 찾을 수 없습니다.")
    if p.author_id != user_id:
        raise HTTPException(status_code=403, detail="본인 글만 수정할 수 있습니다.")

    if title is not None:
        p.title = title
    if content is not None:
        p.content = content
    if image_filename is not None:
        p.image = image_filename

    db.commit()
    db.refresh(p)
    return schemas.PostResponse(
        id=p.id,
        title=p.title,
        content=p.content,
        author=p.author.nickname,
        image=p.image,
    )


def delete_post(db: Session, post_id: int, user_id: int):
    p = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="게시글을 찾을 수 없습니다.")
    if p.author_id != user_id:
        raise HTTPException(status_code=403, detail="본인 글만 삭제할 수 있습니다.")

    db.delete(p)
    db.commit()
    return {"ok": True}
