# Python
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException

from app.models.section import Section
from app.sections.schema import newSection  # Pydantic input schema
from sqlalchemy.orm import selectinload

async def new_section(db: AsyncSession, section_in: newSection) -> Section:
    # 1) Check if exists - MUST use selectinload here too!
    result = await db.execute(
        select(Section)
        .where(Section.name == section_in.name)
        .options(selectinload(Section.employees)) 
    )
    existing = result.scalars().first()

    if existing:
        return existing

    # 2) Build ORM entity
    sec = Section(
        name=section_in.name,
        description=section_in.description,
    )

    # 3) Persist
    try:
        db.add(sec)
        await db.commit()
        # DO NOT use db.refresh(sec) here, it breaks async relationships
        
        # 4) Re-fetch the full object to return
        result = await db.execute(
            select(Section)
            .where(Section.id == sec.id)
            .options(selectinload(Section.employees))
        )
        return result.scalar_one()
        
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=str(e)) 
    # 1) Check if a section with this name already exists
    try:
        result = await db.execute(
            select(Section).where(Section.name == section_in.name)
        )
        existing = result.scalars().first()
    except Exception as e:
        print("Error querying Section:", repr(e))
        raise HTTPException(status_code=500, detail="Failed to check for existing section")

    if existing:
        return existing

    # 2) Build ORM entity from the Pydantic input
    sec = Section(
        name=section_in.name,
        description=section_in.description,
    )

    # 3) Persist and return
    try:
        db.add(sec)
        await db.commit()
        
        # Instead of refresh(sec), we fetch it specifically with the relationship
        stmt = (
            select(Section)
            .options(selectinload(Section.employees)) 
            .where(Section.id == sec.id)
        )
        result = await db.execute(stmt)
        return result.scalar_one()

    except Exception as e:
        await db.rollback()
        # ... error handling
