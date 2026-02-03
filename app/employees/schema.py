from pydantic import BaseModel, EmailStr, Field

class EmployeeCreate(BaseModel):
    id: str
    first_name: str = Field(..., alias="firstname")
    last_name: str = Field(..., alias="lastname")
    email: EmailStr
    section: str | None = Field(None, alias="section")
    
    class Config:
        populate_by_name = True  # Allow both alias and field name