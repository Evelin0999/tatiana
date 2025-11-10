from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app import models
from pydantic import BaseModel

router = APIRouter()

# -------------------- Schemas --------------------
class PostCreate(BaseModel):
    title: str
    content: str
    image_url: str | None = None
    user_id: int

class PostOut(BaseModel):
    id: int
    title: str
    content: str
    image_url: str | None
    user_id: int
    created_at: str

    class Config:
        orm_mode = True

# -------------------- Endpoints --------------------
# Crear post
@router.post("/", response_model=PostOut)
def create_post(post: PostCreate, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == post.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    db_post = models.Post(title=post.title, content=post.content, image_url=post.image_url, user_id=post.user_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

# Listar todos los posts
@router.get("/", response_model=list[PostOut])
def list_posts(db: Session = Depends(get_db)):
    return db.query(models.Post).all()

# Obtener post por ID
@router.get("/{post_id}", response_model=PostOut)
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post no encontrado")
    return post

# Actualizar post
@router.put("/{post_id}", response_model=PostOut)
def update_post(post_id: int, post_data: PostCreate, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post no encontrado")
    post.title = post_data.title
    post.content = post_data.content
    post.image_url = post_data.image_url
    db.commit()
    db.refresh(post)
    return post

# Eliminar post
@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post no encontrado")
    db.delete(post)
    db.commit()
    return
