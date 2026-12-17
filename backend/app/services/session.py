from app.models.subject import Subject
from app.models.session import Sessions
from sqlalchemy.orm import Session
from app.models.attendancesession import SessionAttendance
from fastapi import HTTPException,status,Query
from datetime import datetime,timedelta,timezone
import secrets,qrcode,io,base64,math

class SessionServices:
    @staticmethod
    def generate_qr_code(attendance_url):
        qr=qrcode.make(attendance_url)
        buffer=io.BytesIO()
        qr.save(buffer,format="PNG")

        qr_code=base64.b64encode(
            buffer.getvalue()
        ).decode("utf-8")

        return qr_code
    
    @staticmethod

    def create_session(subject_id,db:Session,current_user,minutes_end):
        subject=db.query(Subject).filter(Subject.id==subject_id).first()
        if not subject:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="such subject not found")
        token=secrets.token_urlsafe(32)

        session=Sessions(
            subject_id=subject_id,
            lecture_id=current_user.id,
            session_token=token,
            expire_at=datetime.now(timezone.utc)+timedelta(minutes=minutes_end)
        )

        attendance_url=f"http://localhost:8000/students/{token}"
        qr_code=SessionServices.generate_qr_code(attendance_url)
        try:
            db.add(session)
            db.commit()
            db.refresh(session)

            return {
                "session":session,
                "attendance_url":attendance_url,
                "qr_code":qr_code
                }
        except Exception:
            db.rollback()
            raise


    @staticmethod
    def  show_student_session_by_id(current_user,session_id,db:Session,page:int,limit:int):
        session=db.query(Sessions).filter(Sessions.id==session_id).first()
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Session with id of {session_id} not found")
        if session.lecture_id!=current_user.id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="access denied")
        attendance=db.query(
            SessionAttendance).filter(
                SessionAttendance.session_id==session_id)
        if not attendance:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"session with id of {session_id} not found")
        
        offset=(page-1)*limit
        total=attendance.count()
        total_page=math.ceil(total/limit)        
        attendance=attendance.offset(offset).limit(limit).all()


        return {
            "Pagination":{
                "page":page,
                "limit":limit,
                "total_students":total,
                "total_pages":total_page
            },
            "session":attendance
        }
    