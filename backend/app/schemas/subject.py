from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class SubjectCreate(BaseModel):
    module_name:str
    code:str


class SubjectUpdate(BaseModel):
    module_name:Optional[str]=None
    code:Optional[str]=None


class SubjectResponse(BaseModel):
    id:int
    module_name:str
    code:str    
    created_at:datetime
    updated_at:datetime