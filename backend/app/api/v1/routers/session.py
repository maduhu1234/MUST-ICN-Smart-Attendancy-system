from fastapi import APIRouter,Depends,Query
from app.core.database import get_db
from sqlalchemy.orm import Session
from app.services.session import SessionServices
from app.models.user import User
from app.schemas.session import ResponseSessipn
from app.core.security import get_current_user
from app.schemas.attendance_session import PaginationResponse

router=APIRouter(prefix="/session",tags=["Sessions"])

@router.post("",response_model=ResponseSessipn)
def session_create(
    subject_id:int,
    minites_to_end:int,
    current_user:User=Depends(get_current_user),
    db:Session=Depends(get_db)
    ):

    return SessionServices.create_session(subject_id,db,current_user,minites_to_end)

@router.get("/{session_id}",response_model=PaginationResponse)
def session_students(
    session_id:int,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user),
    page:int=Query(1,ge=1),
    limit:int=Query(10,ge=10,le=100)):

    return SessionServices.show_student_session_by_id(current_user,session_id,db,page,limit)    

