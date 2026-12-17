from pydantic import BaseModel,Field
from datetime import datetime


class StudentCreate(BaseModel):
    full_name:str=Field(min_length=3,max_length=150)
    regNo:int
    signature:str=Field(min_length=1)


class StudentResponse(BaseModel):
    id:int
    full_name:str
    regNo:int
    created_at:datetime
    updated_at:datetime

class attendanceStudentsResponse(BaseModel):
    full_name:str
    regNo:int