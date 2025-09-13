from fastapi import FastAPI
from .database import engine
from .routers import blog,user,login
from . import models

app=FastAPI()



models.Base.metadata.create_all(bind=engine)

app.include_router(login.router)

app.include_router(blog.router)

app.include_router(user.router)








