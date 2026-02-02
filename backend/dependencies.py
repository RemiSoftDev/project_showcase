



from typing import Annotated
from uuid import UUID

from fastapi import Depends, Header, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.config import get_settings
from app.db.database import SessionLocal


settings = get_settings()

# OAuth2 scheme for Bearer token authentication
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")


# =============================================================================
# Database Dependency
# =============================================================================

def get_db():
    """Yield a database session and ensure cleanup."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


DbSession = Annotated[Session, Depends(get_db)]


# =============================================================================
# User Authentication Dependency
# =============================================================================

async def get_current_user(token: Annotated[str, Depends(oauth2_bearer)]) -> dict:
    """
    Decode JWT token and return user info.
    Raises 401 if token is invalid.
    """
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret,
            algorithms=["HS256"],
            audience="authenticated"
        )
        user_id: str = payload.get("sub")
        email: str = payload.get("email")

        if email is None or user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate user."
            )

        return {"email": email, "id": user_id}

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )


CurrentUser = Annotated[dict, Depends(get_current_user)]


# =============================================================================
# UUID Extraction Helper, eliminates repeated UUID validation
# =============================================================================

def get_user_uuid(user: CurrentUser) -> UUID:
    """
    Extract and validate UUID from user token.
    Raises 401 if user ID is not a valid UUID.
    """
    try:
        return UUID(user.get("id"))
    except (TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid user ID"
        )


UserUUID = Annotated[UUID, Depends(get_user_uuid)]


# =============================================================================
# Admin Authentication Dependencies
# =============================================================================

def admin_auth(x_admin_password: str = Header(...)):
    """
    Verify admin password from header.
    Raises 403 if password is incorrect.
    """
    if x_admin_password != settings.admin_password:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin privileges required"
        )


AdminAuth = Depends(admin_auth)



# Backward compability
# These allow existing code to continue working during migration
db_dependency = DbSession
user_dependency = CurrentUser
