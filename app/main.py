from fastapi import FastAPI, HTTPException
from .tasks import send_email_task, log_time_sync

app = FastAPI()


@app.get("/action")
async def action(sendmail: str = None, talktome: str = None):
    # Handle sendmail
    if sendmail:
        send_email_task.delay(sendmail)
        return {"status": "scheduled", "email": sendmail}

    # Handle talktome
    if talktome is not None:
        now = log_time_sync()
        return {"status": "logged", "time": now}

    # If no correct query params
    raise HTTPException(
        status_code=400,
        detail="Use ?sendmail=<email> OR ?talktome=1"
    )
