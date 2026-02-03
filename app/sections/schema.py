from pydantic import BaseModel

class newSection(BaseModel):
    name: str
    description: str
    employees: list[str] = []