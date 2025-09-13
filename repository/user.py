from fastapi import APIRouter,Depends,status,Response,HTTPException
from .. import schemas,models
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from .. import hashing

def create(req:schemas.User, db : Session = Depends(get_db)):
    new_user=models.User(name=req.name,email=req.email,password=hashing.Hash.bcrypt(req.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get(id:int, db : Session = Depends(get_db),):
    user=db.query(models.User).filter(models.User.id==id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'user with the id {id} is not available')
    return user