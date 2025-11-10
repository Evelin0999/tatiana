from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend import models, schemas
from backend.app.database import get_db
from backend.app.utils import get_current_user
from typing import List

router = APIRouter(prefix="/saved", tags=["Saved"])

@router.post("/posts/{post_id}", response_model=schemas.FavoriteOut, status_code=status.HTTP_201_CREATED)
def save_post(post_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post no encontrado")

    existing = db.query(models.Favorite).filter(models.Favorite.post_id == post_id, models.Favorite.user_id == current_user.id).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Post ya guardado")

    fav = models.Favorite(user_id=current_user.id, post_id=post_id)
    db.add(fav)
    db.commit()
    db.refresh(fav)
    return fav

@router.delete("/posts/{post_id}", status_code=status.HTTP_200_OK)
def unsave_post(post_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    fav = db.query(models.Favorite).filter(models.Favorite.post_id == post_id, models.Favorite.user_id == current_user.id).first()
    if not fav:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Guardado no encontrado")
    db.delete(fav)
    db.commit()
    return {"detail": "Post removido de guardados"}

@router.get("/me", response_model=List[schemas.PostOut])
def get_my_saved(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    # devolver posts guardados por el usuario (puedes personalizar la respuesta)
    favs = db.query(models.Favorite).filter(models.Favorite.user_id == current_user.id).all()
    posts = [db.query(models.Post).filter(models.Post.id == f.post_id).first() for f in favs]
    return posts
