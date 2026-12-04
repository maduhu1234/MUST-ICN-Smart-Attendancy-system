from sqlalchemy.orm import Session
from app.schemas.subject import SubjectCreate,SubjectUpdate
from app.models.subject import Subject
from fastapi import HTTPException,status
from sqlalchemy import and_
class SubjectServices:
    @staticmethod
    def register_subject(db:Session,data:SubjectCreate):
        existsubject=db.query(Subject).filter(and_(
            Subject.module_name==data.module_name,
            Subject.code==data.code)
        ).first()

        
        if existsubject:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="subject already exist")
        subject=Subject(
            code=data.code,
            module_name=data.module_name
        )    

        db.add(subject)
        db.commit()
        db.refresh(subject)

        return subject

    @staticmethod
    def all_subjects(db:Session):
        subject=db.query(Subject).all()
        return subject



    @staticmethod
    def single_subjects(subject_id,db:Session):
        subject=db.query(Subject).filter(Subject.id==subject_id).first()
        if not subject:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"subject with id {subject_id} not  found")
        return subject

    @staticmethod
    def update_subjects(subject_id,data:SubjectUpdate,db:Session):
        subject=db.query(Subject).filter(Subject.id==subject_id).first()
        if not subject:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"subject with id {subject_id} not  found")
        
        existsubject=db.query(Subject).filter(and_(
            Subject.module_name==data.module_name,
            Subject.code==data.code)
        ).first()

        if existsubject:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="subject already exist")

        subject.module_name=data.module_name
        subject.code=data.code
        db.commit()
        db.refresh(subject)

        return subject


    @staticmethod
    def delete_subjects(subject_id,db:Session):
        subject=db.query(Subject).filter(Subject.id==subject_id).first()
        if not subject:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"subject with id {subject_id} not  found")

        db.delete(subject)
        db.commit()

        return {
            "message":"subjects successfuly deleted"
        }
    


        
