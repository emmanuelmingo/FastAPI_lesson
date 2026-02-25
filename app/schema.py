from pydantic import BaseModel, EmailStr # Used for schema validation, checking if input received is in the format expected, Else return an error.
from typing import Optional
from datetime import datetime

class PostBase(BaseModel):
    title : str
    content : str
    published : bool = True # assigned a default value True if none is given
    # rating : Optional[int] = None  Use Optional when you want a field to be optional

class UserResponse(BaseModel):
    id : int
    email: EmailStr

    class Config:
        orm_mode = True

class Post(PostBase):
    id : int
    owner_id : int
    created_at : datetime
    owner: UserResponse

    class Config:
        orm_mode = True # Tells pydantic to read everything and not only dictionaires
    
class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token : str
    token_type : str

class TokenData(BaseModel):
    id : Optional[str] = None