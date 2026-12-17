from fastapi import FastAPI
from app.core.config import settings
from contextlib import asynccontextmanager
from app.core.scheduler import scheduler
from app.api.v1.routers import roleseed,user,auth,students,subject,session


@asynccontextmanager
async def lifespan(app:FastAPI):
    scheduler.start()
    yield
    scheduler.shutdown()


app=FastAPI(title=settings.APP_NAME,lifespan=lifespan)
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(subject.router)
app.include_router(session.router)
app.include_router(students.router)
app.include_router(roleseed.router)

@app.get("/health",tags=["Test Health"])
def test():
    return{
        "status":"Ok",
        "Message":"Welcome to smart attendance"
    }