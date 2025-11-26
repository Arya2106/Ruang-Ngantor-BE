from pydantic import BaseModel
from app.schemas.user import UserRead


class LoginResponse(BaseModel):
    user : UserRead
    access_token: str
    token_type: str

class LoginRequest(BaseModel):
    username: str
    password :str

