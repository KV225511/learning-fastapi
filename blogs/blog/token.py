from datetime import datetime,timedelta,timezone
from typing import Optional
from jose import JWTError,jwt
from fastapi import HTTPException,status
from . import schemas
SECRET_KEY = "754a6da1b49dc330788c4e9d4ece76e3b8c42ab79bfa1cbd32547e0bb99a17d8"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def create_access_token(data:dict,expires_delta:Optional[timedelta]=None):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp':expire})
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt

def verify_user(tokens:str):
    try:
        payload=jwt.decode(tokens,SECRET_KEY,ALGORITHM)
        email=payload.get("sub")
        if email is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Could not validate credentials",header={"WWW-Authentication":"Bearer"})
        token_Data=schemas.TokenData(email=email)
    except JWTError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Could not validate credentials",header={"WWW-Authentication":"Bearer"})
    
    