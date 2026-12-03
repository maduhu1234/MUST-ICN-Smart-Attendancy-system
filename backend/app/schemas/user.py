from pydantic import BaseModel,EmailStr,field_validator,Field
from typing import Optional
from datetime import datetime
import re


class UserCreate(BaseModel):
    full_name:str
    email:EmailStr
    password:str
    phone_number:Optional[str]=Field(example="+255618982523")

    @field_validator("phone_number")
    @staticmethod
    def validate_phonenumber(cls,value):
        if not len(value)==13:
            raise ValueError("invalid phone number")
        if not value.startswith(r"+255"):
            raise ValueError("phone number should start with +255")
        return value


    @field_validator("password")
    @staticmethod
    def validate_password(cls,value):
        if len(value) <8:
            raise ValueError("password should contain atleast 8 character")
        if not re.search(r"[A-Z]",value):
            raise ValueError("password should contain atleast one upper later")
        if not re.search(r"[0-9]",value):
            raise ValueError("password should contain atleast one number")
        return value

    
class UserUpdate(BaseModel):
    full_name:Optional[str]=None
    email:Optional[EmailStr]=None
    phone_number:Optional[str]=None

class UserResponse(BaseModel):
    id:int
    full_name:str
    email:EmailStr
    phone_number:Optional[str]=None
    created_at:datetime
    updated_at:datetime


class ChangePassword(BaseModel):
    old_password:str
    new_password:str

    @field_validator("new_password")
    @staticmethod
    def validate_password(cls,value):
        if len(value) <8:
            raise ValueError("password should contain atleast 8 character")
        if not re.search(r"[A-Z]",value):
            raise ValueError("password should contain atleast one upper later")
        if not re.search(r"[0-9]",value):
            raise ValueError("password should contain atleast one number")
        return value




