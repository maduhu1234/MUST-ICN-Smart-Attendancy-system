from app.core.database import Base
from sqlalchemy import Column,Integer,String,DateTime
from sqlalchemy.orm import relationship
from datetime import datetime,timezone

class Role(Base):

    __tablename__="roles"

    id=Column(Integer,primary_key=True)
    name=Column(String,unique=True)

    created_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc)
        )
    
    updated_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc),
        onupdate=lambda:datetime.now(timezone.utc)
        )

    userrole=relationship("UserRole",back_populates="role")    