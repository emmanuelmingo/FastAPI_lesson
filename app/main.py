from fastapi import FastAPI
from .database import engine
from fastapi.middleware.cors import CORSMiddleware
from .routers import post, user, auth
from . import models


models.Base.metadata.create_all(bind= engine) # Generates all tables using sqlalchemy

app = FastAPI()

origins = ["*"] # the * means every domain can access your app.
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

@app.get("/")
async def root(): # use async only if you have await in your function.
    return {"message": "Hello World"}




