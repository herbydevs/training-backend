from app.models.user import User
from app.models.employee import Employee as employee
from app.auth.schema import UserCreate
from sqlalchemy.ext.asyncio import AsyncSession
from passlib.context import CryptContext
from app.auth.schema import UserLogin
from jose import jwt
from fastapi import HTTPException
from keycloak import KeycloakAdmin
from sqlalchemy import select
from app.utils.auth import KeycloakToolbox

# Create a password context 
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def hash_password(password: str) -> str:
    truncated = password[:72]  
    return pwd_context.hash(truncated)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    truncated = plain_password[:72]
    return pwd_context.verify(truncated, hashed_password)

keycloak_admin = KeycloakToolbox.keycloak_admin

#create new user in both keycloak and local db
async def newUser(db: AsyncSession, user: UserCreate):
    result = await db.execute(select(employee).filter(employee.email == user.email))
    emp = result.scalars().first()
    
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    existing_kc_id = keycloak_admin.get_user_id(user.email)
    if existing_kc_id:
        raise HTTPException(status_code=400, detail="User already exists in Keycloak")
    
    if emp.active.__bool__ != True:
        raise HTTPException(status_code=400, detail="Employee is not active")
    # create user in keycloak
    try:
        new_kc_user = keycloak_admin.create_user({
            "email": user.email,
            "username": user.email,
            "firstName": emp.first_name,
            "lastName": emp.last_name,
            "enabled": True,
            "emailVerified": True,
            "requiredActions": [],
            "credentials": [{"value": user.password, "type": "password", "temporary": False}],
        })
        print(f"✅ Keycloak user created: {new_kc_user}")
    except Exception as e:
        # Debug logs from Keycloak error
        print(f"❌ DEBUG ERROR: {e}")
        if hasattr(e, "response_code"):
            print(f"❌ DEBUG CODE: {e.response_code}")
        if hasattr(e, "response_body"):
            print(f"❌ DEBUG BODY: {e.response_body}")
        raise HTTPException(status_code=400, detail=f"Keycloak user creation failed: {str(e)}")

    # create user in db
    try:
        new_user = User(
            user_id=emp.id,
            email=user.email,
            firstname=emp.first_name,
            lastname=emp.last_name,
            password=hash_password(user.password),
            permissions={"create-user": "true", "delete-user": "false"}  # default permissions
        )
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)
        print(f"✅ User created in database: {new_user.email}")
        return new_user
    except Exception as e:
        await db.rollback()
        print(f"❌ Database error: {e}")
        raise HTTPException(status_code=400, detail=f"Database user creation failed: {str(e)}")

#login user and generate jwt token
async def login(db: AsyncSession, user: UserLogin):
    # 1. Check local DB first
    result = await db.execute(select(User).filter(User.email == user.email))
    dbemployee = await db.execute(select(employee).filter(employee.email == user.email))
    db_user = result.scalars().first()

    if dbemployee.active == False:
        raise HTTPException(status_code=403, detail="Employee is not active")
    
    
    
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found in local database")

    # 2. Verify local password (Optional, but good for local integrity)
    if not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid local credentials")

    # 3. Attempt Keycloak Login
    try:
        print(f"🔑 Attempting Keycloak login for user: {user.email}")
        
        token_response = KeycloakToolbox.keycloak_openid.token(
            username=user.email, 
            password=user.password
        )
        print(f"✅ Keycloak authentication successful")
        return {
            "token": token_response['access_token'], 
            "refresh_token": token_response['refresh_token'],
            "expires_in": token_response['expires_in'],
            "token_type": "Bearer",
            "user_id": db_user.user_id,
            "email": db_user.email
        }
    except Exception as e:
        print(f"❌ Keycloak error type: {type(e).__name__}")
        print(f"❌ Keycloak error message: {str(e)}") 
        if hasattr(e, 'response_code'):
            print(f"❌ Response code: {e.response_code}")
        if hasattr(e, 'response_body'):
            print(f"❌ Response body: {e.response_body}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=401, detail=f"Keycloak authentication failed: {str(e)}")

#pseudo delete
def deleteUser(id):
    return


