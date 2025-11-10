from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List

# --- Users ---
class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True

# --- Posts ---
class PostBase(BaseModel):
    title: str
    content: str
    image_url: Optional[str] = None

class PostCreate(PostBase):
    pass

class PostOut(PostBase):
    id: int
    created_at: datetime
    owner: UserOut
    comments_count: Optional[int] = 0
    likes_count: Optional[int] = 0
    class Config:
        orm_mode = True

# --- Comments ---
class CommentBase(BaseModel):
    content: str

class CommentCreate(CommentBase):
    pass

class CommentOut(CommentBase):
    id: int
    created_at: datetime
    user: UserOut
    class Config:
        orm_mode = True

# --- Likes & Favorites (for responses) ---
class LikeOut(BaseModel):
    id: int
    user_id: int
    post_id: int
    created_at: datetime
    class Config:
        orm_mode = True

class FavoriteOut(BaseModel):
    id: int
    user_id: int
    post_id: int
    created_at: datetime
    class Config:
        orm_mode = True

# --- Auth Tokens ---
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    user_id: Optional[int] = None
