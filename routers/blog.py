from fastapi import APIRouter,Depends,status,Response,HTTPException
from .. import schemas,models
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db

from ..repository import blog
from ..oauth2 import get_current_user


router=APIRouter(prefix='/blog',tags=['blogs'])

@router.get('/',response_model=List[schemas.showBlog])
def all(db : Session = Depends(get_db) , current_user: schemas.User=Depends(get_current_user)):
    return blog.get_all(db)
    

@router.get('/{id}',status_code=200,response_model=schemas.showBlog)
def get(id,db : Session = Depends(get_db), current_user: schemas.User=Depends(get_current_user)):
    return blog.get(id,db)
    
@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def dele(id,db : Session = Depends(get_db), current_user: schemas.User=Depends(get_current_user)):
    return blog.delete(id,db)

@router.post('/',status_code=status.HTTP_201_CREATED)
def create(req:schemas.Blog, db : Session = Depends(get_db), current_user: schemas.User=Depends(get_current_user)):
    return blog.create(req,db)



@router.put('/{id}',status_code=status.HTTP_202_ACCEPTED)
def update(id,req :schemas.Blog , db : Session = Depends(get_db)  , current_user: schemas.User=Depends(get_current_user)):
    return blog.update(id,req,db)
    
