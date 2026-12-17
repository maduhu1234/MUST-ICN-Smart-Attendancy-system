from app.core.database import Base
from sqlalchemy import Column,String,Integer,DateTime,ForeignKey,Date,Boolean
from datetime import datetime,timezone
from sqlalchemy.orm import relationship

class Sessions(Base):

    __tablename__="sessions"

    id=Column(Integer,primary_key=True)
    lecture_id=Column(Integer,ForeignKey("users.id"))
    subject_id=Column(Integer,ForeignKey("subjects.id"))
    date=Column(Date(),default=lambda:datetime.now(timezone.utc).date())
    start_at=Column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))
    expire_at=Column(DateTime(timezone=True))
    status=Column(String,default="Open")
    session_token=Column(String(64),nullable=True,unique=True,index=True)                 
    created_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc)
        )
    updated_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc),
        onupdate=lambda:datetime.now(timezone.utc)
        )    

    user=relationship("User",back_populates="session")
    subject=relationship("Subject",back_populates="session")
    sessionattendance=relationship("SessionAttendance",back_populates="session")