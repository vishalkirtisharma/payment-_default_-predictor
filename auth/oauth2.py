from fastapi import APIRouter,HTTPException,status,Depends
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from db.datebase import get_db
from sqlalchemy.orm import Session
from db.db_user import get_user_by_username
from db.model import DBUser
from db.hash import Hash
from .jwt import create_access_token
from config import ACCESS_TOKEN_EXPIRE_MINUTES
from datetime import timedelta
from db.schemas import TokenBase

router = APIRouter(prefix='/auth',tags=['authentication'])


@router.post('/token',response_model=TokenBase)
def login_for_access_token(form_data:Annotated[OAuth2PasswordRequestForm,Depends()],db:Session=Depends(get_db)):
    user = get_user_by_username(db,form_data.username)
    
    if not Hash.verify_password(user.password,form_data.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Password not match')    
    
    token = create_access_token(username=user.username,user_id=user.id,expire_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    
    return {'access_token':token,'token_type':'bearer'}

