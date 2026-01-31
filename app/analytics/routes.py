from fastapi import APIRouter
from app.analytics import service

router = APIRouter(prefix='/analytics', tags=['analytics'])

@router.get(path='/training-costs')
def trainingcosts():
    return  service.trainingCosts() 