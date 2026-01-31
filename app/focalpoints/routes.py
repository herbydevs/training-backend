from fastapi import APIRouter
from app.focalpoints import service


router = APIRouter(prefix='/focalpoints')


@router.get('/get')
def getfocals():
    return 