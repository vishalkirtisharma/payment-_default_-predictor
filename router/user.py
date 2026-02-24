from fastapi import APIRouter,Depends
from db.schemas import UserDisplay,UserBase
from sqlalchemy.orm.session import Session
from db.datebase import get_db
from db import db_user

router = APIRouter(prefix='/user',tags=['User'])

@router.post('/',response_model=UserDisplay)
def create_user(request:UserBase,db:Session=Depends(get_db)):
    return db_user.create_user(db,request)


@router.get('/get_user',response_model=UserDisplay)
def get_user(username,db:Session=Depends(get_db)):
    return db_user.get_user_by_username(db,username)

