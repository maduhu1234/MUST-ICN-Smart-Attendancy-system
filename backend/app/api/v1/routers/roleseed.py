from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import seedrole


router=APIRouter(prefix="/seed",tags=["Seed Role"])


@router.post("")
def seed(db:Session=Depends(get_db)):
    return seedrole.role(db)