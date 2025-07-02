from datetime import datetime, timedelta, timezone  
from jose import JWTError, jwt
from app.core.config import settings


def create_access_token(
    data: dict, 
    expires_delta: timedelta | None = None
):
    to_encode = data.copy()
    if expires_delta is None:
        
        try:
            minutes = float(settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        except (ValueError, TypeError):
            minutes = 15  # fallback default
        expires_delta = timedelta(minutes=minutes)
    expire = datetime.now(timezone.utc) + expires_delta
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
