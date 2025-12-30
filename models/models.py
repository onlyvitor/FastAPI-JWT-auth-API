from database import Base
from sqlalchemy import Column, Integer, String, Boolean

#create user model and table

class User(Base):

    __tablename__ = 'users'
    #primary key is 
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, nullable=False, unique=True)
    admin = Column(Boolean, default=False)
    password_hash = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)