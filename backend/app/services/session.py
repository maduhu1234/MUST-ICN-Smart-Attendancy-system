from app.models.subject import Subject
from app.models.session import Sessions
from sqlalchemy.orm import Session
from fastapi import HTTPException,status
from datetime import datetime,timedelta
import secrets,qrcode,io,base64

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

    def create_session(subject_id,db:Session,current_user):
        subject=db.query(Subject).filter(Subject.id==subject_id).first()
        if not subject:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="such subject not found")
        token=secrets.token_urlsafe(32)

        session=Sessions(
            subject_id=subject_id,
            lecture_id=current_user.id,
            session_token=token,
            expire_at=datetime.now()+timedelta(minutes=10)
        )

        attendance_url=f"http://localhost:8000/students/{token}"
        qr_code=SessionServices.generate_qr_code(attendance_url)

        db.add(session)
        db.commit()
        db.refresh(session)

        return {
            "session":session,
            "attendance_url":attendance_url,
            "qr_code":qr_code
            }
    