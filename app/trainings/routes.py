from fastapi import FastAPI, APIRouter
from app.trainings import service


router = APIRouter(prefix='/trainings', tags=['trainings'])

@router.get(path="/get-trainings")
def getTrainings():
    return service.getTrainings()