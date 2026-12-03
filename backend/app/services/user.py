from sqlalchemy.orm import Session
from app.schemas.user import UserCreate,UserUpdate,ChangePassword
from app.models.user import User
from app.models.role import Role
from app.core.security import Hashing
from app.models.userrole import UserRole
from fastapi import HTTPException,status

class UserServices:
    @staticmethod
    def user_create(db:Session,data:UserCreate):
        existing=db.query(User).filter(User.email==data.email).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="change your email and register again"
                )
        existingphonenumber=db.query(User).filter(User.phone_number==data.phone_number).first()
        if existingphonenumber:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="phone number already registered"
                )
        user=User(
            full_name=data.full_name,
            email=data.email,
            phone_number=data.phone_number,
            password=Hashing.hash(data.password)
        )
        role=db.query(Role).filter(Role.name=="lecturer").first()
        db.add(user)
        db.flush()
        userrole=UserRole(
            user_id=user.id,
            role_id=role.id    
        )
        db.add(userrole)


        db.commit()
        db.refresh(user)

        return user


    @staticmethod
    def all_user(db:Session):
        user=db.query(User).all()
        return user

    @staticmethod
    def sigle_user(user_id,db:Session):
        user=db.query(User).filter(User.id==user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"user with of of {user_id} not found"
                )
        return user

        
    @staticmethod
    def update_user(user_id,db:Session,data:UserUpdate):
        user=db.query(User).filter(User.id==user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"user with if of {user_id} not found"
                )
        user.email=data.email
        user.full_name=data.full_name
        user.phone_number=data.phone_number

        db.commit()
        db.refresh(user)

        return user
        
    @staticmethod
    def delete_user(user_id,db:Session):
        user=db.query(User).filter(User.id==user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"user with if of {user_id} not found"
                )
        db.delete(user)
        db.commit()

        return{
            "message":f"user with id {user_id} deleted sucessfuly "
        }

    @staticmethod
    def change_password(data:ChangePassword,current_user:User,db:Session):
        user=db.query(User).filter(User.id==current_user.id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"user with id of {current_user.id} not found"
                )
        verified=Hashing.verify_password(data.old_password,user.password)
       
        if not verified:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="wrong old password")
        user.password=Hashing.hash(data.new_password)

        if data.old_password==data.new_password:
            raise HTTPException(status_code=status.HTTP_405_METHOD_NOT_ALLOWED,detail="please write the new password")

        db.commit()
        db.refresh(user)

        return {
            "message":"password changed sucessfuly "
        }
                    