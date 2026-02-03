from fastapi import APIRouter
from app.sections.schema import newSection
from app.sections import service
from app.database.database import get_db
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.section import Section



router = APIRouter(prefix="/sections", tags=["sections"])


#frontend should pass list of employee ids as members

@router.post("/new", response_model=newSection)
async def new_section(section: newSection, db: AsyncSession = Depends(get_db)):
    new_section = Section(
        name=section.name,
        description=section.description,
        employees= section.employees,
    )
    
    return await service.new_section(db ,section)