from fastapi import APIRouter
router = APIRouter(prefix="/recruiters", tags=["Recruiters"])
@router.get("/")
def get_recruiters():
    return {"message": "All Recruiters"}