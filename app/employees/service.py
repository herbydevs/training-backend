from sqlalchemy.ext.asyncio import AsyncSession 
from sqlalchemy import select
from app.models.employee import Employee
from app.employees.schema import EmployeeCreate
import traceback

async def getEmployees():
    print('getting them')

    

async def newEmployee(db: AsyncSession, new_employee: Employee):
    try:
        print(f"DEBUG: Starting getEmployees with employee ID: {new_employee.id}")
        print(f"DEBUG: Employee data - Name: {new_employee.first_name} {new_employee.last_name}, Email: {new_employee.email}")
        
        # Query to check if employee exists
        result = await db.execute(select(Employee).filter(Employee.id == str(new_employee.id)))
        emp = result.scalars().first()

        if not emp:
            print(f"DEBUG: Employee not found, adding new employee: {new_employee.first_name} {new_employee.last_name}")
            db.add(new_employee)
            print("DEBUG: Employee added to session, committing...")
            await db.commit()
            print("DEBUG: Commit successful")
            
            # Refresh to ensure we have the latest data
            await db.refresh(new_employee)
            print(f"DEBUG: Refresh successful, employee ID: {new_employee.id}")
            
            ans = EmployeeCreate(
                id=new_employee.id,
                first_name=new_employee.first_name,
                last_name=new_employee.last_name,
                email=new_employee.email,
                section_id=new_employee.section_id
            )
            print(f"DEBUG: Returning employee: {ans}")
            return ans
        else:
            print(f"DEBUG: Employee already exists with ID: {emp.id}")
            raise Exception("Employee already exists")
    except Exception as e:
        print(f"DEBUG: Error occurred: {str(e)}")
        print(f"DEBUG: Traceback: {traceback.format_exc()}")
        await db.rollback()
        raise Exception(f"Error creating employee: {str(e)}")


def updateEmployee():
    print('updating them')


def deleteEmployee():
    print('deleting them')