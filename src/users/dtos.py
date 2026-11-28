from pydantic import BaseModel,Field
from typing import Annotated

class User(BaseModel):
    name:Annotated[str,Field(...,min_length=3,description="Full Name of the User.",examples=["Aniket Kumar"])]
    username:Annotated[str,Field(...,description="Username of the User")]
    password:Annotated[str,Field(...,description="Password")]
    email:Annotated[str,Field(...,description="Email")]
    
    

class UserResponseSchema(BaseModel):
    name:str
    username:str
    email:str
    id:int
    
    
    
class LoginSchema(BaseModel):
    username:str
    password:str