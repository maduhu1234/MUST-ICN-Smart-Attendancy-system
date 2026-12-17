from sqlalchemy.orm import Session
from app.schemas.student import StudentCreate
from app.models.student import Students
from app.models.session import Sessions
from app.models.attendancesession import SessionAttendance
from fastapi import HTTPException,status
from sqlalchemy.exc import IntegrityError
from datetime import datetime,timezone
class StudentServices:

    @staticmethod
    def closed_expired_session(db:Session):
        now=datetime.now(timezone.utc)
        expired_session=db.query(Sessions).filter(
            Sessions.status=="Open",
            Sessions.expire_at<=now).update({
                Sessions.status:"Closed"},synchronize_session=False)

        db.commit()
        return expired_session
    
    @staticmethod
    def attandance_page(session_token,db:Session):
        session=db.query(Sessions).filter(Sessions.session_token==session_token).first()
        if not session:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="atendace session not found")
        if session.status != "Open":
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=("Attendace Session closed"))
        now=datetime.now(timezone.utc)
        if not session.expire_at or session.expire_at <=now:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="attendance has expired")
        return{
            "message":"Attendance is available",
            "subject_id":session.subject_id,
            "session_token":session.session_token
        }
    @staticmethod
    def check_in(session_token:str,db:Session,data:StudentCreate):
        try:
            #find session using session token
            session=db.query(Sessions).filter(Sessions.session_token==session_token).first()
            if not session:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="invalid attendace link")
            if session.status!="Open":
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=("Attendace Session closed"))

            #check expiration
            now=datetime.now(timezone.utc)

            if not session.expire_at or session.expire_at <=now:
                session.status="Closed"
                db.commit()
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="attendance has expired")
            #finf students
            student=db.query(Students).filter(Students.regNo==data.regNo).first()

            if not student:
                #if not present created new student
                student=Students(
                    full_name=data.full_name,
                    regNo=data.regNo
                )    
                db.add(student)
                db.flush()   
        
            existattendance=db.query(
                SessionAttendance).filter(
                    SessionAttendance.student_id==student.id,
                    SessionAttendance.session_id==session.id).first()
            if existattendance:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="you have alredy check in")
            attendance=SessionAttendance(
                student_id=student.id,
                session_id=session.id,
                signature=data.signature
            )

            db.add(attendance)
            db.commit()
            db.refresh(attendance)
            if not session.expire_at or session.expire_at <=now:
                attendance.status="Closed"
                db.commit()
                db.refresh(attendance)            

            return {
                "message":"congraturation checked in "
            }
        except IntegrityError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Attendance recorf already exist or registration number is already used")
        except Exception:
            db.rollback()
            raise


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
    


        
