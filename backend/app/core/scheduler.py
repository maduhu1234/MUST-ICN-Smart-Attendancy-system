from apscheduler.schedulers.background import BackgroundScheduler
from app.services.students import StudentServices
from app.core.database import sessionLocal

def close_expired_sessions():
    db=sessionLocal()
    try:
        StudentServices.closed_expired_session(db)
    except Exception as e:
        db.rollback()
        print("Scheduler error:",e)

    finally:
        db.close()
scheduler=BackgroundScheduler(timezone="UTC")
scheduler.add_job(
        close_expired_sessions,
        trigger="interval",
        seconds=10,
        id="close_expired_sessions",
        replace_existing=True
    )