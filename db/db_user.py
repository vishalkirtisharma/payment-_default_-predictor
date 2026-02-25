from .schemas import UserBase
from sqlalchemy.orm.session import Session
from .model import DBUser
from .hash import Hash
from fastapi import status
from fastapi.exceptions import HTTPException

def create_user(db:Session,request:UserBase):
    user_data = request.model_dump()
    user_data['password'] = Hash.bcrypt(user_data['password'])
    
    new_user = DBUser(**user_data)
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
    
    
def get_user_by_username(db:Session,username:str):
    user = db.query(DBUser).filter(DBUser.username==username).first()
    
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'User with Username: {username} not found')
    
    return user



def delete_user(db: Session, username: str):
    user = db.query(DBUser).filter(DBUser.username == username).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with Username: {username} not found"
        )
    
    db.delete(user)
    db.commit()
    
    return {"Success": "Deleted"}