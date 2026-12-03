from fastapi import APIRouter,Depends
from app.services.user import UserServices
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.user import UserUpdate,UserCreate,UserResponse,ChangePassword
from typing import List
from app.core.security import get_current_user
from app.models.user import User




router=APIRouter(prefix="/users",tags=["Users"])


@router.post("",response_model=UserResponse)
def create_user(data:UserCreate,db:Session=Depends(get_db)):
    return UserServices.user_create(db,data)

@router.get("/",response_model=List[UserResponse])
def all_user(db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return UserServices.all_user(db)


@router.get("/{user_id}",response_model=UserResponse)
def single_user(user_id:int,db:Session=Depends(get_db)):
    return UserServices.sigle_user(user_id,db)


@router.put("/{user_id}",response_model=UserResponse)
def update_user(user_id:int,data:UserUpdate,db:Session=Depends(get_db)):
    return UserServices.update_user(user_id,db,data)


@router.delete("/{user_id}")
def delete_user(user_id:int,db:Session=Depends(get_db)):
    return UserServices.delete_user(user_id,db)


@router.patch("/password")
def change_password(data:ChangePassword,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    return UserServices.change_password(data,current_user,db)