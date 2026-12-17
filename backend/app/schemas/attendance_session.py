from pydantic import BaseModel,ConfigDict
from app.schemas.student import attendanceStudentsResponse
from typing import List
from datetime import datetime

class AttendanceResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id:int
    session_id:int
    checkin_time:datetime
    signature:str
    status:bool
    students:attendanceStudentsResponse

class Paginations(BaseModel):
    page:int
    limit:int
    total_students:int
    total_pages:int

class PaginationResponse(BaseModel):
    Pagination:Paginations
    session:List[AttendanceResponse]