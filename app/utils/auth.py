from jose import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.user import User
from keycloak import KeycloakAdmin
from keycloak import KeycloakOpenID
import os

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

class KeycloakToolbox:
    _keycloak_openid = None
    _keycloak_admin = None

    @classmethod
    def get_keycloak_openid(cls):
        if cls._keycloak_openid is None:
            client_secret = os.getenv("KEYCLOAK_ACCOUNT_SECRET") or None
            cls._keycloak_openid = KeycloakOpenID(
                server_url=os.getenv("KEYCLOAK_SERVER_URL"),
                client_id=os.getenv("KEYCLOAK_CLIENT_ID"),
                realm_name=os.getenv("KEYCLOAK_REALM"),
                client_secret_key=client_secret
            )
            print(f"✅ KeycloakOpenID initialized")
            print(f"   Server: {os.getenv('KEYCLOAK_SERVER_URL')}")
            print(f"   Realm: {os.getenv('KEYCLOAK_REALM')}")
            print(f"   Client ID: {os.getenv('KEYCLOAK_CLIENT_ID')}")
        return cls._keycloak_openid

    @classmethod
    def get_keycloak_admin(cls):
        if cls._keycloak_admin is None:
            cls._keycloak_admin = KeycloakAdmin(
                server_url=os.getenv("KEYCLOAK_SERVER_URL"),
                username=os.getenv("KEYCLOAK_ADMIN_USER"),
                password=os.getenv("KEYCLOAK_PASSWORD"),
                realm_name=os.getenv("KEYCLOAK_REALM"),
                user_realm_name=os.getenv("USER_RELAM_NAME"),
                client_id=os.getenv("KEYCLOAK_ADMIN_ID"),
                client_secret_key=os.getenv("KEYCLOAK_CLIENT_SECRET"),
            )
            print(f"✅ KeycloakAdmin initialized")
        return cls._keycloak_admin

    def __init__(self):
        self.public_key = "-----BEGIN PUBLIC KEY-----\n...\n-----END PUBLIC KEY-----"

    def get_token_payload(self, token: str):
        """Decodes and verifies the token locally (No Network Call)"""
        try:
            return jwt.decode(
                token, 
                self.public_key, 
                algorithms=["RS256"], 
                audience="fastapi-backend"
            )
        except Exception:
            raise HTTPException(status_code=401, detail="Invalid or expired token")

    def require_permission(self, permission: str):
        """A 'Dependency Factory' to use in FastAPI routes"""
        def dependency(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
            # 1. Get user ID from token
            payload = self.get_token_payload(token)
            kc_uid = payload.get("sub")

            # 2. Check local Database for permissions
            user = db.query(User).filter(User.keycloak_uid == kc_uid).first()
            if not user:
                raise HTTPException(status_code=404, detail="User not in system")
            
            # 3. Validation logic
            user_perms = [p.name for p in user.permissions]
            if permission not in user_perms:
                raise HTTPException(
                    status_code=403, 
                    detail=f"Missing required permission: {permission}"
                )
            return user
            
        return dependency

# Initialize Keycloak clients at module level
KeycloakToolbox.keycloak_openid = KeycloakToolbox.get_keycloak_openid()
KeycloakToolbox.keycloak_admin = KeycloakToolbox.get_keycloak_admin()