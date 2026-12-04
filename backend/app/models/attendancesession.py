from app.core.database import Base
from sqlalchemy import Column,Integer,DateTime,ForeignKey,Boolean,UniqueConstraint,Text
from datetime import datetime,timezone
from sqlalchemy.orm import relationship

class SessionAttendance(Base):

    __table_args__=(
        UniqueConstraint(
            "student_id",
            "session_id",
            name="unique_student_session"
        ),
    )

    __tablename__="sessionsattendances"

    id=Column(Integer,primary_key=True)
    student_id=Column(Integer,ForeignKey("students.id"))
    session_id=Column(Integer,ForeignKey("sessions.id"))
    checkin_time=Column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))
    signature=Column(Text,nullable=True)
    status=Column(Boolean,default=True)
                     
    created_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc)
        )
    updated_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc),
        onupdate=lambda:datetime.now(timezone.utc)
        )    

    students=relationship("Students",back_populates="sessionattendance")
    session=relationship("Sessions",back_populates="sessionattendance")