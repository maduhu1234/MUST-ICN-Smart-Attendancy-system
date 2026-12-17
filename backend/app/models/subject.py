from app.core.database import Base
from sqlalchemy import Column,String,Integer,DateTime
from datetime import datetime,timezone
from sqlalchemy.orm import relationship


class Subject(Base):
    __tablename__="subjects"

    id=Column(Integer,primary_key=True)
    module_name=Column(String,nullable=False)
    code=Column(String,unique=False,nullable=False)

    created_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc)
        )
    updated_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc),
        onupdate=lambda:datetime.now(timezone.utc)
        )  

    session=relationship("Sessions",back_populates="subject")     