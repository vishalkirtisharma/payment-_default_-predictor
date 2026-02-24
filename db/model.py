from .datebase import Base
from sqlalchemy import Column,String,Integer,DateTime,Boolean


class DBUser(Base):
    __tablename__ = 'user'
    
    id  = Column(Integer,primary_key=True)
    username = Column(String,nullable=False)
    email = Column(String,nullable=False)
    password =Column(String,nullable=False)
    is_active = Column(Boolean,default=False)
