
from sqlalchemy.orm import Session
from fastapi import APIRouter,Depends,status,Response,HTTPException
from .. import schemas,models
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db

def get_all(db : Session = Depends(get_db)):
    blogs=db.query(models.Blog).all()
    return blogs

def create(req:schemas.Blog,db:Session= Depends(get_db)):
    new_blog=models.Blog(title=req.title,body=req.body,user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def delete(id:int,db:Session= Depends(get_db)):
    blog=db.query(models.Blog).filter(models.Blog.id==id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Blog with the id {id} is not available')
    else:
        blog.delete(synchronize_session=False)
   
    db.commit()
    return "done"

def get(id,db : Session = Depends(get_db)):
    blog=db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Blog with the id {id} is not available')
        # response.status_code=status.HTTP_404_NOT_FOUND
        # return {'detail':f'Blog with the id {id} is not available'}

    return blog

def update(id,req :schemas.Blog , db : Session = Depends(get_db)):
    blog=db.query(models.Blog).filter(models.Blog.id==id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Blog with the id {id} is not available')
    else:
        blog.update({"title":req.title,"body":req.body})
        
    return 'updated'
