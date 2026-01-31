from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    email : EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    user_id: str
    email: EmailStr

    class Config:
        from_attributes = True # This allows Pydantic to read SQLAlchemy models


class LoginResponse(BaseModel):
    token: str
    refresh_token: str
    expires_in: int
    token_type: str
    user_id: str
    email: EmailStr