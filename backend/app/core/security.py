from pwdlib import PasswordHash
from jose import jwt,JWTError
from datetime import datetime,timedelta
from app.core.config import settings
from fastapi import Depends,HTTPException,status
from sqlalchemy.orm import Session
from app.core.database import get_db
from fastapi.security import OAuth2PasswordBearer
from app.models.user import User
from app.models.userrole import UserRole
from app.models.role import Role

oauth2_schema=OAuth2PasswordBearer(tokenUrl="/login/user")

hash_password=PasswordHash.recommended()


class Hashing:
    @staticmethod
    def hash(password):
        return hash_password.hash(password)

    @staticmethod
    def verify_password(plain_password,hashed_password):
        return hash_password.verify(plain_password,hashed_password)


def create_access_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now()+timedelta(minutes=settings.EXPIRE_ACCESS_TOKEN)
    to_encode.update({"exp":expire})
    token=jwt.encode(to_encode,settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    return token

def decode_token(token):
    try:
        payload=jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        return payload
    except JWTError as e:
        return None


def get_current_user(db:Session=Depends(get_db),token:str=Depends(oauth2_schema)):
    payload=decode_token(token)
    if not payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="expire or invalid token")
    email=payload.get("sub")
    if not email:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="token has no user information")
    user=db.query(User).filter(User.email==email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="no user found")

    return user    

def role_required(required_role:str):
    def role_check(db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
        role=db.query(Role).join(
            Role,UserRole.role_id==Role.id).filter(
                UserRole.user_id==current_user.id).all()

        role_name=[ur.name for ur in role.name]

        if "admin" in role_name:
            return current_user
        if required_role not in role_name:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="role not allowed")
        return current_user
    role_check

    


