from app.core.database import Base
from sqlalchemy import Column,String,Integer,BigInteger,DateTime
from datetime import datetime,timezone


class Students(Base):

    __tablename__="students"

    id=Column(Integer,primary_key=True)
    full_name=Column(String,nullable=False)
    regNo=Column(BigInteger,nullable=False,unique=True)
    

    created_at=Column(
        DateTime(timezone=True),
        default=datetime.now(timezone.utc)
        )
    updated_at=Column(
        DateTime(timezone=True),
        default=datetime.now(timezone.utc),
        onupdate=datetime.now(timezone.utc)
        )