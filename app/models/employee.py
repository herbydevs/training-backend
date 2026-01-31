from  sqlalchemy  import Column, Integer, String, DateTime, func
from sqlalchemy.dialects.postgresql import JSONB
from app.database.database import Base
from sqlalchemy.dialects.postgresql import JSON


class Employee(Base):
    __tablename__ = "employees"

    # Must be 'id' to match your CREATE TABLE statement
    id = Column(String, primary_key=True, index=True) 
    email = Column(String, unique=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    past_sections = Column(JSON, nullable=True)
    current_section = Column(String(255))
    assigned_role = Column(Integer)  # Fixed: was String, should be Integer
    active = bool() # Added active field
