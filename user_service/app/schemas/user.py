from pydantic import BaseModel

class UserResponse(BaseModel):
    received_phone: str
    full_name: str

class GetUserRequest(BaseModel):
    phone: str
