from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.database import get_db
from app.roles.schema import RoleCreate
from app.models.role import Role
from app.roles import service


router = APIRouter(prefix="/roles", tags=["roles"])

@router.post("/new")
async def newRole(role: RoleCreate, db: AsyncSession = Depends(get_db)):
    # Convert Pydantic schema to SQLAlchemy model
    new_role = Role(
        name=role.name,
        description=role.description
    )
    return await service.newRole(db, new_role)