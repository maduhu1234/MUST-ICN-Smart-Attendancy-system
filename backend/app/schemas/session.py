from pydantic import BaseModel,AnyHttpUrl
from datetime import datetime,date
from typing import Optional


class SessionResponse(BaseModel):
    id:int
    lecture_id:int
    subject_id:int
    date:date
    start_at:datetime
    expire_at:Optional[datetime]=None
    status:str
    created_at:datetime
    updated_at:Optional[datetime]=None

class ResponseSessipn(BaseModel):
    session:SessionResponse
    attendance_url:AnyHttpUrl
    qr_code:str   