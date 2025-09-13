from passlib.context import CryptContext
pwd_cxt=CryptContext(schemes=["bcrypt"],deprecated="auto")
class Hash():
    def bcrypt(password:str):
        return pwd_cxt.hash(password)
    def verify(hashed_pw,plain_pw):
        return pwd_cxt.verify(plain_pw,hashed_pw)