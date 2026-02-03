from sqlalchemy import Column, Integer, String, DateTime, func
from app.database.database import Base

class Role(Base):
    __tablename__ = "roles"

    # Must be 'id' to match your CREATE TABLE statement
    id = Column(Integer, primary_key=True, index=True) 
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    active = bool() # Added active field
