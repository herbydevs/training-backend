from pydantic import BaseModel, Field

class RoleCreate(BaseModel):
    name: str = Field(..., alias="role_name")
    description: str | None = Field(None, alias="role_description")

    class Config:
        populate_by_name = True  # Allow both alias and field name