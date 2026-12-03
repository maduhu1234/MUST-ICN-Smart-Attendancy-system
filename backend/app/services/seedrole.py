from sqlalchemy.orm import Session
from app.models.role import Role
from fastapi import HTTPException,status

roles=[
    {"name":"student"},
    {"name":"lecturer"},
    {"name":"admin"},
    {"name":"super_admin"}
]


def role(db:Session):
    for data in roles:
        existrole=db.query(Role).filter(Role.name==data["name"]).first()
        if existrole:
            #raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="roles alredy created")
            continue
        rolee=Role(
            name=data["name"]
        )
        db.add(rolee)
    db.commit()  

    return{
        "message":"Role seeded sucessfuly"
    }  

