from .. import models,oauth2
from sqlalchemy.orm import Session
from fastapi import Response,status, HTTPException, Depends, APIRouter
from ..database import get_db
from typing import List, Optional
from ..schema import PostBase, Post

router = APIRouter(
    prefix= "/posts",
    tags= ["Posts"]
)

@router.get("/", response_model=List[Post])# We use List when we want to send back more than one object to the User.
def get_all_post(db: Session = Depends(get_db), limit : int = 10, search: Optional[str] = ""):
    post = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).all()
    return post

@router.post("/", status_code= status.HTTP_201_CREATED, response_model = Post)  # Response_model simply follows the schema of how data should be sent to the user.
def create_post(post : PostBase,db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    newPost = models.Post(owner_id = current_user.id, **post.dict()) # the double star is to unpack the dictionary
    db.add(newPost)
    db.commit()
    db.refresh(newPost) # a function to return the new post created
    # post.dict()  Turns it to a dictionary
    return newPost

@router.get("/{id}", status_code= status.HTTP_302_FOUND) # to change default status code
def get_post(id: int, response: Response,db: Session = Depends(get_db)):# id : int checks if its an integer and response extends the class Response so i can change status codes
    # post = find_post(id)
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f" post with {id} not found") # using this is more clearner
        # response.status_code = status.HTTP_404_NOT_FOUND
    return post
    
@router.delete("/{id}")
def delete_post(id:int ,db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f" post with {id} not found") # using this is more clearner
        # response.status_code = status.HTTP_404_NOT_FOUND
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail="Not authorized to perform reuested action")
    
    post.delete(synchronize_session = False)
    db.commit()