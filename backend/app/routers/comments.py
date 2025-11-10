from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app import models
from pydantic import BaseModel

router = APIRouter()


class CommentCreate(BaseModel):
    content: str
    user_id: int
    post_id: int

class CommentOut(BaseModel):
    id: int
    content: str
    user_id: int
    post_id: int
    created_at: str

    class Config:
        orm_mode = True

# -------------------- Endpoints --------------------
# Crear comentario
@router.post("/", response_model=CommentOut)
def create_comment(comment: CommentCreate, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == comment.user_id).first()
    post = db.query(models.Post).filter(models.Post.id == comment.post_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    if not post:
        raise HTTPException(status_code=404, detail="Post no encontrado")
    db_comment = models.Comment(content=comment.content, user_id=comment.user_id, post_id=comment.post_id)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment

# Listar todos los comentarios
@router.get("/", response_model=list[CommentOut])
def list_comments(db: Session = Depends(get_db)):
    return db.query(models.Comment).all()

# Obtener comentario por ID
@router.get("/{comment_id}", response_model=CommentOut)
def get_comment(comment_id: int, db: Session = Depends(get_db)):
    comment = db.query(models.Comment).filter(models.Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Comentario no encontrado")
    return comment

# Actualizar comentario
@router.put("/{comment_id}", response_model=CommentOut)
def update_comment(comment_id: int, comment_data: CommentCreate, db: Session = Depends(get_db)):
    comment = db.query(models.Comment).filter(models.Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Comentario no encontrado")
    comment.content = comment_data.content
    db.commit()
    db.refresh(comment)
    return comment

# Eliminar comentario
@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_comment(comment_id: int, db: Session = Depends(get_db)):
    comment = db.query(models.Comment).filter(models.Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Comentario no encontrado")
    db.delete(comment)
    db.commit()
    return
