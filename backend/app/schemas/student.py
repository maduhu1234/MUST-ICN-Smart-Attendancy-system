from pydantic import BaseModel
from datetime import datetime


class StudentCreate(BaseModel):
    full_name:str
    regNo:int


class StudentResponse(BaseModel):
    id:int
    full_name:str
    regNo:int
    created_at:datetime
    updated_at:datetime