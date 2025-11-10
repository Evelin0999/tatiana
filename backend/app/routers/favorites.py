from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from backend.app.database import get_db
from backend.app import models

router = APIRouter()

# -------------------- Endpoints --------------------
# Agregar favorito
@router.post("/{user_id}/{post_id}", status_code=status.HTTP_201_CREATED)
def add_favorite(user_id: int, post_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not user or not post:
        raise HTTPException(status_code=404, detail="Usuario o Post no encontrado")
    fav = models.Favorite(user_id=user_id, post_id=post_id)
    db.add(fav)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Ya guardaste este post")
    return {"message": "Post agregado a favoritos"}

# Quitar favorito
@router.delete("/{user_id}/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_favorite(user_id: int, post_id: int, db: Session = Depends(get_db)):
    fav = db.query(models.Favorite).filter_by(user_id=user_id, post_id=post_id).first()
    if not fav:
        raise HTTPException(status_code=404, detail="Favorito no encontrado")
    db.delete(fav)
    db.commit()
    return

# Listar favoritos de un usuario
@router.get("/user/{user_id}")
def favorites_for_user(user_id: int, db: Session = Depends(get_db)):
    favs = db.query(models.Favorite).filter(models.Favorite.user_id == user_id).all()
    return [{"post_id": f.post_id, "created_at": f.created_at} for f in favs]
