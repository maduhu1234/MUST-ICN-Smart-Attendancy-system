from app.core.database import Base
from sqlalchemy import Column,String,Integer,BigInteger,DateTime
from sqlalchemy.orm import relationship
from datetime import datetime,timezone


class Students(Base):

    __tablename__="students"

    id=Column(Integer,primary_key=True)
    full_name=Column(String,nullable=False)
    regNo=Column(BigInteger,nullable=False,unique=True)
    

    created_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc)
        )
    updated_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc),
        onupdate=lambda:datetime.now(timezone.utc)
        )

    sessionattendance=relationship("SessionAttendance",back_populates="students")