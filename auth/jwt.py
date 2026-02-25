# pip install 'python-jose[cryptography]'
# Generate a 256-bit (32-byte) secret key in hex
# [System.BitConverter]::ToString((1..32 | ForEach-Object {Get-Random -Maximum 256})).Replace("-", "")
from config import SECRET_KEY,ALGORITHM
from datetime import timedelta,datetime,timezone
from jose import jwt,JWTError
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException,status
from sqlalchemy.orm import Session
from db.datebase import get_db
from db import db_user
oauth2_bearer = OAuth2PasswordBearer(tokenUrl='/auth/token')


def create_access_token(username:str,user_id:int,expire_delta:timedelta):
    encode = {'sub':username,'id':user_id}
    expire = datetime.now(timezone.utc)+expire_delta
    encode.update({'exp':expire})    
    return jwt.encode(encode,SECRET_KEY,algorithm=ALGORITHM)



def get_current_user(token:str=Depends(oauth2_bearer),db:Session=Depends(get_db)):
    validation_error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail='could not validate user')
    
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username:str = payload.get('sub')
        user_id:int = payload.get('id')
        if username is None or user_id is None:
            raise validation_error
    
    except JWTError:
            raise validation_error
    
    user = db_user.get_user_by_username(db=db,username=username)
    
    if user is None:
            raise validation_error
        
    return user