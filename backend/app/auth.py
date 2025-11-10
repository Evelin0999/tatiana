from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from backend.database import get_db
from backend import models, schemas, utils

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # OAuth2PasswordRequestForm tiene username y password; usamos email en username o podrías usar username
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user:
        # tambien intentar buscar por username si prefieres:
        user = db.query(models.User).filter(models.User.username == form_data.username).first()

    if not user or not utils.verify_password(form_data.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales inválidas",
                            headers={"WWW-Authenticate": "Bearer"})

    access_token = utils.create_access_token(data={"user_id": user.id})
    return {"access_token": access_token, "token_type": "bearer"}
