from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from backend.app.database import get_db
from backend.app import models

router = APIRouter()

# -------------------- Endpoints --------------------
# Dar like
@router.post("/{user_id}/{post_id}", status_code=status.HTTP_201_CREATED)
def add_like(user_id: int, post_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not user or not post:
        raise HTTPException(status_code=404, detail="Usuario o Post no encontrado")
    like = models.Like(user_id=user_id, post_id=post_id)
    db.add(like)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Ya le diste like a este post")
    return {"message": "Like agregado"}

# Quitar like
@router.delete("/{user_id}/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_like(user_id: int, post_id: int, db: Session = Depends(get_db)):
    like = db.query(models.Like).filter_by(user_id=user_id, post_id=post_id).first()
    if not like:
        raise HTTPException(status_code=404, detail="Like no encontrado")
    db.delete(like)
    db.commit()
    return

# Listar likes de un post
@router.get("/post/{post_id}")
def likes_for_post(post_id: int, db: Session = Depends(get_db)):
    likes = db.query(models.Like).filter(models.Like.post_id == post_id).all()
    return [{"user_id": l.user_id, "created_at": l.created_at} for l in likes]
