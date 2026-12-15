
from fastapi import FastAPI
from job_portal.routers import (
    authentication,
    candidate,
    recruiter,
    jobs,
    applications,
    admin
)
app = FastAPI(
    title="Job Portal Management System",
    description="Job Portal Backend APIs",
    version="1.0.0"
)
app.include_router(authentication.router)
app.include_router(candidate.router)
app.include_router(recruiter.router)
app.include_router(jobs.router)
app.include_router(applications.router)
app.include_router(admin.router)
@app.get("/")
def home():
    return {
        "message": "Welcome to Job Portal Management System",
        "status": "Running"
    }