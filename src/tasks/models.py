from sqlalchemy import Column,Integer,String,Boolean,ForeignKey

from src.utils.db import Base

# Base is responisble to connect my table or models to actual db

class TaskModel(Base):
    __tablename__="user tasks"
    
    id=Column(Integer,primary_key=True)
    title=Column(String)
    description=Column(String)
    is_Completed=Column(Boolean,default=False)
    user_id=Column(Integer,ForeignKey("user_table.id",ondelete="CASCADE"))
    