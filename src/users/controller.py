from src.users.dtos import User,LoginSchema
from sqlalchemy.orm import Session
from fastapi import HTTPException,status,Request,BackgroundTasks
from src.users.models import UserModel
from src.utils.settings import settings
from pwdlib import PasswordHash
from datetime import datetime,timedelta
from jwt.exceptions import InvalidTokenError
from src.utils.mail import send_email
import jwt

password_hash=PasswordHash.recommended()

# function of hashing the password
def get_hash_password(password):
    return password_hash.hash(password)
    


#comparing the password

def verify_password(plain_password,hash_password):
    return password_hash.verify(plain_password,hash_password)


async def register(body:User,db:Session,bg_task:BackgroundTasks):
    # print(body)
    # check username already exist or not
    existUser=db.query(UserModel).filter(UserModel.username==body.username).first()
    if existUser:
        raise HTTPException(status_code=401,detail="User already exist")
    
    is_email=db.query(UserModel).filter(UserModel.email== body.email).first()
    
    # check email already exist or not
    if is_email:
        raise HTTPException(status_code=400,detail="Email Already exist.")
    
    # hash the password
    hash_password=get_hash_password(body.password)
    
    # creating the object of user model
    
    newUser=UserModel(
        name=body.name,
        username=body.username,
        hash_password=hash_password,
        email=body.email
    )
    
    
    db.add(newUser)
    db.commit()
    db.refresh(newUser)
    # send mail for confirmation
    # res=await send_email([newUser.email])  
    # print(res)
    
    bg_task(send_email([newUser.email]))
    
    return newUser
    
    
def login(body:LoginSchema,db:Session):
    # check username exist or not 
    exist_user=db.query(UserModel).filter(UserModel.username==body.username).first()
    
    if not exist_user:
        raise HTTPException(status_code=401,detail="User doesn't Exist")
    
    
    # # check email is valid or not
    
    # is_email=db.query(UserModel).filter(UserModel.email==body.email).first()
    
    # if not is_email:
    #     raise HTTPException(detail="Invalid email")
    
    #compare the password
    if not verify_password(body.password,exist_user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Incorrect Password")
    
    exp_time=datetime.now()+timedelta(minutes=settings.EXP_TIME)
    
    token=jwt.encode({"_id":exist_user.id,"username":exist_user.username,"exp":exp_time},settings.JWT_SECRET,settings.ALGORITHM)
    
    return {"token":token}



#validate the token

def is_authenticated(request:Request,db=Session):
    try:
        token=request.headers.get('authorization')
        if not token:
            raise HTTPException(status_code=401,detail="you are unauthorized")
        
        token=token.split(" ")[-1]
            
            
        data=jwt.decode(token,settings.JWT_SECRET,settings.ALGORITHM)
        user_id=data.get('_id')
        # exp_time=data.get("exp")
        # current_time=datetime.now().timestamp()
            
        # if current_time > exp_time:
        #     raise HTTPException(status_code=400,detail="You are unauthorized")
            
        user=db.query(UserModel).filter(UserModel.id==user_id).first()
            
        if not user: 
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are unauthorized.")
            
        return user
    except:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Please logged in again")