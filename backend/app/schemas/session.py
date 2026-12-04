from pydantic import BaseModel
from datetime import datetime,date
from typing import Optional


class SessionResponse(BaseModel):
    id:int
    lecture_id:int
    subject_id:int
    date:date
    start_at:datetime
    expire_at:Optional[datetime]=None
    status:bool
    created_at:datetime
    updated_at:Optional[datetime]=None