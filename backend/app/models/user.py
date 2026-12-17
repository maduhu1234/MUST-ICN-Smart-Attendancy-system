from app.core.database import Base
from sqlalchemy import Column,Integer,String,DateTime
from sqlalchemy.orm import relationship
from datetime import datetime,timezone



class User(Base):

    __tablename__="users"


    id=Column(Integer,primary_key=True)
    full_name=Column(String,nullable=False)
    email=Column(String,unique=True,nullable=False)
    password=Column(String,nullable=False)
    phone_number=Column(String,nullable=True,unique=True)
    created_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc)
        )
    
    updated_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc),
        onupdate=datetime.now(timezone.utc)
        )


    userrole=relationship("UserRole",back_populates="user")    
    session=relationship("Sessions",back_populates="user")