from fastapi import FastAPI, APIRouter
from app.employees import service
from sqlalchemy.ext.asyncio import AsyncSession 
from app.database.database import get_db
from app.employees.schema import EmployeeCreate
from app.models.employee import Employee
from fastapi import Depends

router = APIRouter(prefix="/employees", tags=["employees"])


@router.post("/getEmployees", response_model=EmployeeCreate)
async def getEmployees(employee: EmployeeCreate, db: AsyncSession = Depends(get_db)):
    # # Convert Pydantic schema to SQLAlchemy model
    # new_employee = Employee(
    #     id=str(employee.id),
    #     first_name=employee.first_name,
    #     last_name=employee.last_name,
    #     email=employee.email
    # )
    # return await service.getEmployees(db, new_employee)
    print('getting them')

@router.post("/new")
async def newEmployee(employee: EmployeeCreate, db: AsyncSession = Depends(get_db)):
    # Convert Pydantic schema to SQLAlchemy model
    new_employee = Employee(
        id=str(employee.id),
        first_name=employee.first_name,
        last_name=employee.last_name,
        email=employee.email
    )
    return await service.newEmployee(db, new_employee)


@router.put("/updateEmployee")
async def updateEmployee():
    return service.updateEmployee()

@router.delete("/deleteEmployee")
async def deleteEmployee():
    return service.deleteEmployee()