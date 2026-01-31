from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import JSONB
from app.database.database import Base


class User(Base):
    __tablename__ = "users"

    user_id = Column(String, primary_key=True, index=True)
    email = Column(String(150), unique=True, nullable=False, index=True)
    password = Column(String(150), nullable=False)
    permissions = Column(JSONB, nullable=False)
    firstname = Column(String(100), nullable=False)
    lastname = Column(String(100), nullable=False)