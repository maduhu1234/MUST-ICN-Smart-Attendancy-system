from fastapi import APIRouter,Depends
from app.core.database import get_db
from sqlalchemy.orm import Session
from app.services.session import SessionServices
from app.models.user import User
from app.schemas.session import SessionResponse
from app.core.security import get_current_user

router=APIRouter(prefix="/session",tags=["Sessions"])

@router.post("")
def session_create(
    subject_id:int,
    current_user:User=Depends(get_current_user),
    db:Session=Depends(get_db)
    ):

    return SessionServices.create_session(subject_id,db,current_user)

