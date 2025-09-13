from fastapi import APIRouter,Depends
from .. import schemas,models
from sqlalchemy.orm import Session
from ..database import get_db

from ..repository import user

router=APIRouter(tags=['user'],prefix='/user')


@router.post('/',response_model=schemas.ShowUser)
def create_user(req:schemas.User, db : Session = Depends(get_db)):
    return user.create(req,db)

    


@router.get('/{id}',response_model=schemas.ShowUser)
def get_user(id:int, db : Session = Depends(get_db)):
    return user.get(id,db)
   