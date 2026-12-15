
from fastapi import APIRouter
router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)
@router.get("/")
def authentication_home():
    return {
        "message": "Job Portal Authentication API"
    }
