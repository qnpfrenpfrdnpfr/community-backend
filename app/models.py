# backend/app/models.py
from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    nickname = Column(String, nullable=False)
    password = Column(String, nullable=False)
    profile_image = Column(String, nullable=True)

    posts = relationship("Post", back_populates="author")
    
    # 🔥 foreign_keys 반드시 지정!
    comments = relationship(
        "Comment",
        back_populates="author",
        foreign_keys="Comment.author_id"
    )


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    image = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.now)

    author_id = Column(Integer, ForeignKey("users.id"))
    author = relationship("User", back_populates="posts")

    comments = relationship("Comment", back_populates="post")


class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.now)

    author_id = Column(Integer, ForeignKey("users.id"))
    post_id = Column(Integer, ForeignKey("posts.id"))

    # 🔥 foreign_keys 반드시 지정!
    author = relationship(
        "User",
        back_populates="comments",
        foreign_keys=[author_id]
    )
    post = relationship("Post", back_populates="comments")
