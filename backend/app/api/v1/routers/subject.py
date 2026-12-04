from fastapi import APIRouter,Depends
from app.core.database import get_db
from sqlalchemy.orm import Session
from app.services.subject import SubjectServices
from app.schemas.subject import SubjectCreate,SubjectResponse,SubjectUpdate
from typing import List


router=APIRouter(prefix="/subjects",tags=["Subjects"])

@router.post("",response_model=SubjectResponse)
def create_subjects(data:SubjectCreate,db:Session=Depends(get_db)):
    return SubjectServices.register_subject(db,data)

@router.get("/all",response_model=List[SubjectResponse])
def all_subjects(db:Session=Depends(get_db)):
    return SubjectServices.all_subjects(db)

@router.get("/{subject_id}",response_model=SubjectResponse)
def single_subjects(subject_id:int,db:Session=Depends(get_db)):
    return SubjectServices.single_subjects(subject_id,db)


@router.put("/{subject_id}",response_model=SubjectResponse)
def single_subjects(subject_id:int,data:SubjectUpdate,db:Session=Depends(get_db)):
    return SubjectServices.update_subjects(subject_id,data,db)

@router.delete("/{subject_id}")
def delete_subjects_record(subject_id:int,db:Session=Depends(get_db)):
    return SubjectServices.delete_subjects(subject_id,db)
