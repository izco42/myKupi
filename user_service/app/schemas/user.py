from pydantic import BaseModel

class GetUserByTelegramIdRequest(BaseModel):
    telegram_id: str

class UserResponse(BaseModel):
    customer_code: str
    full_name: str

class GetUserRequest(BaseModel):
    customer_code: str
