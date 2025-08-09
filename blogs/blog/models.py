from .database import Base
from sqlalchemy import Column,Integer,String,ForeignKey
from sqlalchemy.orm.relationships import Relationship


class Blog(Base):
    __tablename__='Blogs'
    id=Column(Integer,primary_key=True,index=True)
    title=Column(String)
    body=Column(String)
    user_id=Column(Integer,ForeignKey("users.id"))
    creator=Relationship("User",back_populates="Blogs")
    
class User(Base):
    __tablename__='users'
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    email=Column(String)
    password=Column(String)
    
    Blogs=Relationship('Blog',back_populates="creator")
