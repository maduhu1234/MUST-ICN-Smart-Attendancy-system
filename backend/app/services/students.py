from sqlalchemy.orm import Session
from app.schemas.student import StudentCreate
from app.models.student import Students
from fastapi import HTTPException,status

class StudentServices:
    @staticmethod
    def create_records(db:Session,data:StudentCreate):
        existstudent=db.query(Students).filter(Students.regNo==data.regNo).first()
        if existstudent:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="student already exist")
        student=Students(
            full_name=data.full_name,
            regNo=data.regNo
        )    

        db.add(student)
        db.commit()
        db.refresh(student)

        return {
            "message":"congraturation checked in "
        }


    @staticmethod
    def all_students_record(db:Session):
        student=db.query(Students).all()
        return student



    @staticmethod
    def single_students_record(student_id,db:Session):
        student=db.query(Students).filter(Students.id==student_id).first()
        if not student:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"student with id {student_id} not  found")
        return student


    @staticmethod
    def delete_students_record(student_id,db:Session):
        student=db.query(Students).filter(Students.id==student_id).first()
        if not student:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"student with id {student_id} not  found")

        db.delete(student)
        db.commit()

        return {
            "message":"students successfuly deleted"
        }
    


        
