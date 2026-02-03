from  sqlalchemy  import Column, Integer, String, DateTime, func
from sqlalchemy.dialects.postgresql import JSONB
from app.database.database import Base
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import text
import uuid


class Section(Base):
    __tablename__ = "sections"
    id = Column(
        UUID(as_uuid=True), 
        primary_key=True, 
        default=uuid.uuid4,  # Python-side generation
        server_default=text("gen_random_uuid()") # DB-side generation
    )
    name = Column(String, unique=True, nullable=False)
    description = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    employees = relationship("Employee", back_populates="section")
    


class Role(Base):
    __tablename__ = "roles"

    # Must be 'id' to match your CREATE TABLE statement
    id = Column(Integer, primary_key=True, index=True) 
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    active = bool() # Added active field


class SectionEmployeeLink(Base):
    __tablename__ = "section_members"

    id = Column(Integer, primary_key=True, index=True)
    section_id = Column(String, nullable=False)
    assigned_at = Column(DateTime, server_default=func.now())
    active = bool() # Added active field