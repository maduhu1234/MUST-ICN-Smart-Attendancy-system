from fastapi import APIRouter,Depends
from app.core.database import get_db
from sqlalchemy.orm import Session
from app.services.students import StudentServices
from app.schemas.student import StudentCreate,StudentResponse
from typing import List
from fastapi.responses import HTMLResponse


router=APIRouter(prefix="/students",tags=["Students  records"])

@router.get("/check-in/{session_token}")
def attendance_page(
    session_token:str,
    db:Session=Depends(get_db)
):
    return StudentServices.attandance_page(session_token,db)

@router.post("/{session_token}")
def create_students_record(session_token:str,data:StudentCreate,db:Session=Depends(get_db)):
    return StudentServices.check_in(session_token,db,data)

@router.get("/all",response_model=List[StudentResponse])
def all_students_record(db:Session=Depends(get_db)):
    return StudentServices.all_students_record(db)

@router.get("/{student_id}",response_model=StudentResponse)
def single_students_record(student_id:int,db:Session=Depends(get_db)):
    return StudentServices.single_students_record(student_id,db)

@router.delete("/{student_id}")
def delete_students_record(student_id:int,db:Session=Depends(get_db)):
    return StudentServices.delete_students_record(student_id,db)
