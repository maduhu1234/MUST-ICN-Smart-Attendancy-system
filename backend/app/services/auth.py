from sqlalchemy.orm import Session
from app.models.user import User
from fastapi import HTTPException,status
from app.core.security import Hashing,create_access_token

def login_user(email:str,password:str,db:Session):
    user=db.query(User).filter(User.email==email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="wrong email or password")
    verified=Hashing.verify_password(password,user.password)
    if not verified:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="wrong email or password")

    token =create_access_token({"sub":user.email})

    return{
        "access_token":token,
        "token_type":"Bearer"
    }