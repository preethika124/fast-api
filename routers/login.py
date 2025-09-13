from fastapi import APIRouter,Depends,status,HTTPException
from .. import schemas,database,models
from sqlalchemy.orm import Session
from ..hashing import Hash
from ..token import create_access_token
from fastapi.security import OAuth2PasswordRequestForm

router=APIRouter(tags=['login'])

@router.post('/login')
def login(req:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(database.get_db)):
    user=db.query(models.User).filter(models.User.name==req.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Invalid credentials')
    if not Hash.verify(user.password,req.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Invalid password')
    access_token = create_access_token(data={"sub": user.name})
    return {"access_token": access_token, "token_type": "bearer"}
    
