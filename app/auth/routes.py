from fastapi import APIRouter
from app.auth import service
from app.auth.schema import UserCreate, UserLogin, LoginResponse
from app.auth import schema
from app.database.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

router = APIRouter(prefix="/auth", tags=["AUTH"])


@router.post("/login", response_model=LoginResponse)
async def login(user:UserLogin,db: AsyncSession = Depends(get_db)):
    user = await service.login(db, user)
    return user


@router.post("/register", response_model=schema.UserResponse)
async def register(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    # You MUST await the database operation
    user = await service.newUser(db, user_data) 
    return user

