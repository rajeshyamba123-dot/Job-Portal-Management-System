from fastapi import APIRouter, HTTPException
from fastapi import APIRouter
from pydantic import BaseModel
class JobCreate(BaseModel):
    title: str
    location: str
class JobUpdate(BaseModel):
    title: str
    location: str
class JobPatch(BaseModel):
    location: str | None = None
    title: str | None = None
router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"]
)
jobs = [
    {"id": 101, "title": "Python Developer", "location": "Hyderabad"},
    {"id": 102, "title": "Java Developer", "location": "Bangalore"},
    {"id": 103, "title": "Python Developer", "location": "Chennai"},
    {"id": 104, "title": "Data Analyst", "location": "Hyderabad"}
]
@router.get("/")
def get_jobs():
    return jobs
@router.get("/search")
def search_jobs(title: str = None, location: str = None):
    result = []
    for job in jobs:
        if title and title.lower() not in job["title"].lower():
            continue
        if location and location.lower() != job["location"].lower():
            continue
        result.append(job)
    return result
@router.post("/")
def create_job(job: JobCreate):
    new_job = {
        "id": max(j["id"] for j in jobs) + 1,
        "title": job.title,
        "location": job.location
    }
    jobs.append(new_job)
    return {
        "message": "Job created successfully",
        "job": new_job
    }

@router.patch("/{job_id}")
def patch_job(job_id: int, job: JobPatch):

    for existing_job in jobs:
        if existing_job["id"] == job_id:

            if job.title is not None:
                existing_job["title"] = job.title
            if job.location is not None:
                existing_job["location"] = job.location
            return {
                "message": "Job partially updated",
                "job": existing_job
            }
    raise HTTPException(
        status_code=404,
        detail="Job not found"
    )

@router.put("/{job_id}")
def update_job(job_id: int, job: JobUpdate):
    for existing_job in jobs:
        if existing_job["id"] == job_id:
            existing_job["title"] = job.title
            existing_job["location"] = job.location
            return {
                "message": "Job updated successfully",
                "job": existing_job
            }
    return {"message": "Job not found"}
@router.delete("/{job_id}")
def delete_job(job_id: int):
    for index, job in enumerate(jobs):
        if job["id"] == job_id:
            deleted_job = jobs.pop(index)
            return {
                "message": "Job deleted successfully",
                "job": deleted_job
            }
    raise HTTPException(
        status_code=404,
        detail="Job not found"
    )
@router.get("/{job_id}")
def get_job_by_id(job_id: int):
    for job in jobs:
        if job["id"] == job_id:
            return job
    return {"message": "Job not found"}
