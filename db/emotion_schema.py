from pydantic import BaseModel


class UserCreate(BaseModel):
    user_name: str
    message: str


class UserResponse(BaseModel):
    user_id: int
    detected_emotion: str
    response: str