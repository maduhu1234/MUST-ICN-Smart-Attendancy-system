from fastapi import APIRouter,Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.auth import login_user


router=APIRouter(prefix="/login",tags=["Authentication"])

@router.post("/user")
def login(db:Session=Depends(get_db),data:OAuth2PasswordRequestForm=Depends()):
    return login_user(data.username,data.password,db)
