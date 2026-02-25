from fastapi import APIRouter
from db.emotion_schema import UserCreate
from controllers.emotion import adduser

router = APIRouter()

@router.post("/adduser")
def create_user(data: UserCreate):
    return adduser(data.user_name, data.message)