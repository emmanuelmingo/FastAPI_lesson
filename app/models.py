from sqlalchemy import Column, Integer, String, Boolean,TIMESTAMP,text,ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Post(Base):
    __tablename__ = "post"

    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    published = Column(Boolean, default=True)
    created_at = Column(TIMESTAMP(timezone=True), nullable= False, server_default=text("now()"))
    owner_id = Column(Integer, ForeignKey("Users.id", ondelete= "CASCADE"), nullable= False)

    owner = relationship("User") # Fetches the user of the post using the owner_id

class User(Base):
    __tablename__ = "Users"

    id = Column(Integer, primary_key= True, nullable= False)
    email = Column(String,unique=True, nullable=False)
    password = Column(String, nullable= False)
    