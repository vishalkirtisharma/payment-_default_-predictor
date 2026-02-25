from fastapi import APIRouter,Depends,status
from db.schemas import UserDisplay,UserBase
from sqlalchemy.orm.session import Session
from db.datebase import get_db
from db import db_user
from auth.jwt import oauth2_bearer


router = APIRouter(prefix='/user',tags=['User'])

@router.post('/create_user',response_model=UserDisplay,status_code=status.HTTP_201_CREATED)
def create_user(request:UserBase,db:Session=Depends(get_db)):
    return db_user.create_user(db,request)


@router.get('/get_user',response_model=UserDisplay)
def get_user(username,db:Session=Depends(get_db),token:str=Depends(oauth2_bearer)):
    return db_user.get_user_by_username(db,username)


@router.delete('/delete_user/{username}',status_code=status.HTTP_204_NO_CONTENT)
def delete_user(username:str,db:Session=Depends(get_db),token:str=Depends(oauth2_bearer)):
    return db_user.delete_user(db,username)