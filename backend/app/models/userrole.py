from app.core.database import Base
from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime,timezone

class UserRole(Base):

    __tablename__="userroles"

    id=Column(Integer,primary_key=True)

    user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"))
    role_id=Column(Integer,ForeignKey("roles.id"))

    created_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc)
        )
    
    updated_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc),
        onupdate=lambda:datetime.now(timezone.utc)
        )

    user=relationship("User",back_populates="userrole")
    role=relationship("Role",back_populates="userrole")
