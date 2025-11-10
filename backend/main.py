from fastapi import FastAPI
from app.database import engine, Base
from app import models
from app.routers import users, posts, comments, likes, favorites


# Crear tablas automáticamente (solo desarrollo)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AGRO DEET API 🌱")

# Routers
app.include_router(users.router, prefix="/users", tags=["Usuarios"])
app.include_router(posts.router, prefix="/posts", tags=["Posts"])
app.include_router(comments.router, prefix="/comments", tags=["Comentarios"])
app.include_router(likes.router, prefix="/likes", tags=["Likes"])
app.include_router(favorites.router, prefix="/favorites", tags=["Favoritos"])

@app.get("/")
def root():
    return {"message": "Bienvenido a AGRO DEET API 🚀"}
@app.get("/tienda")
def tienda():
    return {"message": "Bienvenido a la tienda de AGRO DEET 🌾"}
